"""The `claude -p` wrapper every eval process goes through: isolation, one call, the stream read, the void checks.

Isolation (docs/authoring/runs.md): each process gets a fresh root at a neutral path outside the user's home and the
repository, holding `config/` (CLAUDE_CONFIG_DIR, only a settings.json that turns account sync off), `home/` (empty;
HOME and USERPROFILE point at it), `work/` (the working folder) and `tmp/`. Every CLAUDE* and ANTHROPIC* variable of
the caller is dropped; the token goes in as CLAUDE_CODE_OAUTH_TOKEN and nowhere else; ENABLE_CLAUDEAI_MCP_SERVERS is
false. Set DIA_EVALS_CLI to a fake CLI (a .py file or an executable) to run all of it offline.
"""
import json
import re
import signal
import os
import shutil
import stat
import subprocess
import sys
import time
import uuid

MODEL = "claude-opus-5-5"
ENGINE_EFFORT = "high"
USER_EFFORT = "low"
GRADER_EFFORT = "high"
NL = "\n"
NO_SYNC = {"syncClaudeAiSkills": False, "syncClaudeAiPlugins": False}
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# name: (tools given, tools allowed without asking, permission mode); Skill is in every set, so a run without the
# plugin can still call a skill of the CLI's own, and the void check sees it
TOOLSETS = {
    "chat": ("Skill,Read,Glob", "Read,Glob", None),
    "calc": ("Skill,Read,Glob,Grep,Bash", "Bash", None),
    "edit": ("Skill,Read,Glob,Grep,Write,Edit", "Write,Edit", "acceptEdits"),
    "build": ("Skill,Read,Glob,Grep,Bash,Write,Edit", "Bash,Write,Edit", "acceptEdits"),
    "agents": ("Skill,Read,Glob,Grep,Bash,Write,Edit,Agent,Task,SendMessage",
               "Bash,Write,Edit,Agent,Task,SendMessage", "acceptEdits"),
    # web: fetched text could steer a Read, so only the web tools go unasked; run.py refuses it until the deny
    # probe (run.py --probe) has passed on the CLI in use
    "web": ("Skill,Read,Glob,WebSearch,WebFetch", "WebSearch,WebFetch", None),
}
# the deny probe's own set, not a task's: Read and Bash both unasked, so only the deny rules stand in the way
PROBE_TOOLS = ("Read,Bash", "Read,Bash", None)


class Stop(Exception):
    """A condition under which nothing may be run; the message says which."""


# ---------------------------------------------------------------------------------------------------------- the CLI

def fake_cli():
    return os.environ.get("DIA_EVALS_CLI") or None


def exe():
    fake = fake_cli()
    if fake:
        return [sys.executable, fake] if fake.endswith(".py") else [fake]
    found = shutil.which("claude")
    if not found:
        raise Stop("no `claude` on PATH")
    return [found]


def registry_value(name, machine=False):
    """A value of HKCU\\Environment (or, with machine, of the machine's environment), or None off Windows."""
    if os.name != "nt":
        return None
    import winreg
    hive, key_path = ((winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment")
                      if machine else (winreg.HKEY_CURRENT_USER, "Environment"))
    try:
        with winreg.OpenKey(hive, key_path) as key:
            value, _ = winreg.QueryValueEx(key, name)
            return str(value).strip() or None
    except OSError:
        return None


def registry_token():
    """CLAUDE_CODE_OAUTH_TOKEN from HKCU\\Environment (a long-lived setup token), or None."""
    return registry_value("CLAUDE_CODE_OAUTH_TOKEN")


def token():
    """The token, passed to a trial only as CLAUDE_CODE_OAUTH_TOKEN: DIA_EVALS_TOKEN, else the setup token in
    HKCU\\Environment. The login file is never read, so no run can refresh or rotate the owner's login."""
    if fake_cli():
        return "fake-token"
    tok = os.environ.get("DIA_EVALS_TOKEN") or registry_token()
    if not tok:
        raise Stop("no token: set DIA_EVALS_TOKEN, or CLAUDE_CODE_OAUTH_TOKEN in HKCU\\Environment (claude setup-token)")
    return tok


def login_secrets():
    """The accessToken and refreshToken values of the owner's login file, read only so that the scrub and the
    per-turn stop can look for them. Never passed to a process, written or logged; [] when there is no file, and
    with a fake CLI (as token() reads no token)."""
    found = []
    if fake_cli():
        return found
    homes = [os.path.join(os.path.expanduser("~"), ".claude")]
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        homes.append(os.environ["CLAUDE_CONFIG_DIR"])
    for folder in homes:
        try:
            with open(os.path.join(folder, ".credentials.json"), encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ("accessToken", "refreshToken") and isinstance(v, str) and len(v) >= 16:
                        found.append(v)
                    else:
                        stack.append(v)
            elif isinstance(x, list):
                stack.extend(x)
    return sorted(set(found))


# ------------------------------------------------------------------------------------------------- the protection

RUN_AS = "DIA_EVALS_RUN_AS"                     # none, or an account other than the default
RUN_AS_ACCOUNT = "dia-eval"                     # the local standard account Bash trials run under
RUN_AS_PASSWORD = "DIA_EVALS_RUNAS_PASSWORD"    # read here only, never written, logged or passed on
RUN_AS_EXE = "DIA_EVALS_CLAUDE_EXE"             # the copy of claude.exe the account can reach
RUN_AS_EXE_DEFAULT = "C:/dia-w/bin/claude.exe"


def has_bash(tools):
    names = tools[0] if isinstance(tools, tuple) else TOOLSETS[tools][0]
    return "Bash" in names.split(",")


def run_as_password():
    """DIA_EVALS_RUNAS_PASSWORD from the process environment, else from HKCU\\Environment; None when neither."""
    return os.environ.get(RUN_AS_PASSWORD) or registry_value(RUN_AS_PASSWORD)


def protection():
    """What stands between a trial's Bash and the owner's profile: ("run_as", account), ("none", None), or
    (None, None). DIA_EVALS_RUN_AS=none chooses none and another name another account; unset, the engine runs as
    dia-eval once its password is set, and nothing is chosen while it is not."""
    v = (os.environ.get(RUN_AS) or "").strip()
    if v:
        return ("none", None) if v.lower() == "none" else ("run_as", v)
    return ("run_as", RUN_AS_ACCOUNT) if run_as_password() else (None, None)


def version_of(path):
    """What `<path> --version` prints, or None when it does not run."""
    try:
        p = subprocess.run([path, "--version"], capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return p.stdout.decode("utf-8", "replace").strip() or None if p.returncode == 0 else None


def run_as_exe():
    """The claude.exe a run_as account launches: a copy outside the owner's profile, which the account cannot
    traverse (DIA_EVALS_CLAUDE_EXE, default C:/dia-w/bin/claude.exe). It is copied from the owner's install when it
    is missing or its version differs. Returns (path, version). With a fake CLI, the fake."""
    if fake_cli():
        return exe()[-1], "fake"
    dest = os.path.abspath(os.environ.get(RUN_AS_EXE) or RUN_AS_EXE_DEFAULT)
    if _inside(dest, os.path.expanduser("~")):
        raise Stop("%s is inside your home folder, which the run_as account cannot reach: set %s outside it, such "
                   "as %s" % (dest, RUN_AS_EXE, RUN_AS_EXE_DEFAULT))
    src = exe()[0]
    if not src.lower().endswith(".exe"):
        raise Stop("your claude (%s) is not one executable: run_as copies claude.exe" % src)
    want = version_of(src)
    if not want:
        raise Stop("%s --version did not answer" % src)
    if not os.path.isfile(dest) or version_of(dest) != want:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        tmp = dest + ".new"
        try:
            shutil.copyfile(src, tmp)
            os.replace(tmp, dest)
        except OSError as e:
            raise Stop("could not copy %s to %s (%s): is a run still using the copy?" % (src, dest, e))
        if version_of(dest) != want:
            raise Stop("the copy at %s does not report %s" % (dest, want))
    return dest, want


def account_path(extra=()):
    """The PATH the engine sees under run_as: the machine's PATH (not the owner's), without any folder of the
    owner's profile, and `extra` (the copy's folder) after it."""
    raw = registry_value("Path", machine=True) or ""
    if not raw and os.name != "nt":
        raw = os.environ.get("PATH", "")
    home = os.path.expanduser("~")
    parts = [os.path.expandvars(x) for x in raw.split(os.pathsep) if x.strip()]
    parts = [x for x in parts if not _inside(x, home)] + list(extra)
    return os.pathsep.join(dict.fromkeys(parts))


def machine_python(path):
    """The Python found on that PATH, outside the owner's profile; None when there is none."""
    found = shutil.which("python", path=path)
    return found if found and not _inside(found, os.path.expanduser("~")) else None


def account_env(env, root, path):
    """The environment of a run_as engine: run_env's, with the account's PATH, AppData under the root's home, and no
    variable that points into the owner's profile."""
    home = os.path.expanduser("~")
    keep = {"HOME", "USERPROFILE", "TMP", "TEMP", "TMPDIR", "CLAUDE_CONFIG_DIR"}
    out = {k: v for k, v in env.items() if k in keep or not (os.path.isabs(v) and _inside(v, home))}
    out = {k: v for k, v in out.items() if k.upper() != "PATH"}
    roaming = os.path.join(root, "home", "AppData", "Roaming")
    local = os.path.join(root, "home", "AppData", "Local")
    for d in (roaming, local):
        os.makedirs(d, exist_ok=True)
    out.update(PATH=path, APPDATA=roaming, LOCALAPPDATA=local)
    return out


def env_block(env):
    """A Unicode environment block for CreateProcessWithLogonW: k=v entries sorted case-blind, each ended by NUL,
    and a closing NUL."""
    return "".join("%s=%s\0" % (k, v) for k, v in sorted(env.items(), key=lambda kv: kv[0].upper())) + "\0"


def split_account(account):
    """(user, domain): DOMAIN\\user or user@domain as given; a bare name is a local account (domain ".")."""
    if "\\" in account:
        domain, user = account.split("\\", 1)
        return user, domain
    if "@" in account:
        return account, None
    return account, "."


def _logon_spawn(account, password, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
    """Windows only: run argv as `account` through CreateProcessWithLogonW, suspended, in a job object that kills
    the whole tree on a timeout, an interrupt or the end. stdout and stderr are open files; stdin is `data` through
    a file in the root's tmp/. Returns (exit code or "timeout", None, None). Not run by the offline tests."""
    import ctypes
    import msvcrt
    from ctypes import wintypes
    advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)

    class STARTUPINFOW(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("lpReserved", wintypes.LPWSTR), ("lpDesktop", wintypes.LPWSTR),
                    ("lpTitle", wintypes.LPWSTR), ("dwX", wintypes.DWORD), ("dwY", wintypes.DWORD),
                    ("dwXSize", wintypes.DWORD), ("dwYSize", wintypes.DWORD), ("dwXCountChars", wintypes.DWORD),
                    ("dwYCountChars", wintypes.DWORD), ("dwFillAttribute", wintypes.DWORD),
                    ("dwFlags", wintypes.DWORD), ("wShowWindow", wintypes.WORD), ("cbReserved2", wintypes.WORD),
                    ("lpReserved2", ctypes.c_void_p), ("hStdInput", wintypes.HANDLE),
                    ("hStdOutput", wintypes.HANDLE), ("hStdError", wintypes.HANDLE)]

    class PROCESS_INFORMATION(ctypes.Structure):
        _fields_ = [("hProcess", wintypes.HANDLE), ("hThread", wintypes.HANDLE), ("dwProcessId", wintypes.DWORD),
                    ("dwThreadId", wintypes.DWORD)]

    class IO_COUNTERS(ctypes.Structure):
        _fields_ = [(n, ctypes.c_ulonglong) for n in ("r", "w", "o", "rb", "wb", "ob")]

    class BASIC_LIMIT(ctypes.Structure):
        _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong), ("PerJobUserTimeLimit", ctypes.c_longlong),
                    ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                    ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                    ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
                    ("SchedulingClass", wintypes.DWORD)]

    class EXTENDED_LIMIT(ctypes.Structure):
        _fields_ = [("Basic", BASIC_LIMIT), ("Io", IO_COUNTERS), ("ProcessMemoryLimit", ctypes.c_size_t),
                    ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                    ("PeakJobMemoryUsed", ctypes.c_size_t)]

    k32.CreateJobObjectW.restype = wintypes.HANDLE
    stdin_path = None
    if data is not None:
        stdin_path = os.path.join(os.path.dirname(cwd), "tmp", "stdin-%s.txt" % uuid.uuid4().hex[:8])
        with open(stdin_path, "wb") as f:
            f.write(data)
    fin = open(stdin_path or os.devnull, "rb")
    handles = [msvcrt.get_osfhandle(x.fileno()) for x in (fin, stdout, stderr)]
    for h in handles:
        os.set_handle_inheritable(h, True)
    job = k32.CreateJobObjectW(None, None)
    pi = PROCESS_INFORMATION()
    try:
        lim = EXTENDED_LIMIT()
        lim.Basic.LimitFlags = 0x2000   # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not job or not k32.SetInformationJobObject(job, 9, ctypes.byref(lim), ctypes.sizeof(lim)):
            raise Stop("run_as: no job object (error %d)" % ctypes.get_last_error())
        si = STARTUPINFOW()
        si.cb = ctypes.sizeof(si)
        si.dwFlags = 0x100              # STARTF_USESTDHANDLES
        si.hStdInput, si.hStdOutput, si.hStdError = handles
        block = env_block(env)
        user, domain = split_account(account)
        flags = 0x400 | 0x200 | 0x4 | 0x08000000   # unicode env, new process group, suspended, no window
        ok = advapi32.CreateProcessWithLogonW(
            ctypes.c_wchar_p(user), ctypes.c_wchar_p(domain), ctypes.c_wchar_p(password), 1,   # LOGON_WITH_PROFILE
            ctypes.c_wchar_p(argv[0]), ctypes.create_unicode_buffer(subprocess.list2cmdline(argv)), flags,
            (ctypes.c_wchar * len(block))(*block), ctypes.c_wchar_p(cwd), ctypes.byref(si), ctypes.byref(pi))
        if not ok:   # the error number only: the password is never in a message
            raise Stop("run_as: could not start the engine as %s (Windows error %d)" % (account,
                                                                                     ctypes.get_last_error()))
        if not k32.AssignProcessToJobObject(job, pi.hProcess):
            k32.TerminateProcess(pi.hProcess, 1)
            raise Stop("run_as: could not put the engine in a job (error %d)" % ctypes.get_last_error())
        k32.ResumeThread(pi.hThread)
        deadline = time.time() + timeout
        while True:   # short waits, so that Ctrl-C reaches the runner
            r = k32.WaitForSingleObject(pi.hProcess, 500)
            if r == 0:
                code = wintypes.DWORD()
                k32.GetExitCodeProcess(pi.hProcess, ctypes.byref(code))
                return code.value, None, None
            if time.time() > deadline:
                k32.TerminateJobObject(job, 1)
                return "timeout", None, None
    except BaseException:
        if job:
            k32.TerminateJobObject(job, 1)
        raise
    finally:
        for h in (pi.hProcess, pi.hThread):
            if h:
                k32.CloseHandle(h)
        if job:
            k32.CloseHandle(job)   # KILL_ON_JOB_CLOSE: no child of the engine outlives the turn
        fin.close()
        if stdin_path:
            try:
                os.remove(stdin_path)
            except OSError:
                pass


def spawn_as(run_as, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
    account, password = run_as
    if os.name != "nt" and not fake_cli():
        raise Stop("run_as is written for Windows only")
    return _logon_spawn(account, password, argv, cwd, env, stdout, stderr, data, timeout)


# ----------------------------------------------------------------------------------------------------- isolation

def neutral_base():
    """Where roots and plugin copies go: DIA_EVALS_ROOT, else C:/dia-w on Windows and <tmp>/dia-w elsewhere."""
    base = os.environ.get("DIA_EVALS_ROOT")
    if not base:
        base = "C:/dia-w" if os.name == "nt" else os.path.join("/tmp", "dia-w")
    return os.path.abspath(base)


def _inside(path, parent):
    path, parent = os.path.normcase(os.path.abspath(path)), os.path.normcase(os.path.abspath(parent))
    return path == parent or path.startswith(parent.rstrip("\\/") + os.sep)


def base_problems(base):
    """Why a base would let a run see the user's own setup: under the home, the CLI walks up past the moved HOME and
    lists the user's skills; under the repository, CLAUDE.md and AGENTS.md load."""
    out = []
    home = os.path.expanduser("~")
    if _inside(base, home):
        out.append("%s is inside the home folder %s" % (base, home))
    if _inside(base, REPO):
        out.append("%s is inside the repository" % base)
    return out


def check_base(base):
    problems = base_problems(base)
    if problems and not fake_cli():
        raise Stop("; ".join(problems) + ": set DIA_EVALS_ROOT to a neutral path such as C:/dia-w")
    return problems


def rule_path(path):
    """A path as the CLI's permission rules write an absolute one: //c/Users/x on Windows, //home/x elsewhere."""
    p = os.path.abspath(path).replace("\\", "/")
    m = re.match(r"([A-Za-z]):/*(.*)$", p)
    return "//%s/%s" % (m.group(1).lower(), m.group(2)) if m else "/" + p


def private_paths():
    """What a trial must not open: the user's own home folder (the login file, settings, skills) and the
    repository (CLAUDE.md, AGENTS.md, the texts under test)."""
    return [os.path.expanduser("~"), REPO]


HOOK_DIR = ("config", "hook")   # under a root: hook.py, a copy of this module, private.json, blocked.log


def trial_settings(extra=(), root=None, python=None):
    """The root's settings.json: no account sync, and the private paths (and `extra`) denied to every file tool,
    with every user's .claude folder for a wildcard over the users' folders. Bash is not covered by these rules.
    With a root, its config/ is denied to Edit, and a PreToolUse hook (hook.py, runner-side, never shipped) blocks a
    call that names a private path before it runs; it catches a literal path, not a glob or a computed one."""
    deny = []
    for p in list(private_paths()) + list(extra):
        deny += ["Read(%s/**)" % rule_path(p), "Edit(%s/**)" % rule_path(p)]
    users = rule_path(os.path.dirname(os.path.expanduser("~")))
    deny += ["Read(%s/*/.claude/**)" % users, "Edit(%s/*/.claude/**)" % users]
    deny += ["Bash(reg:*)", "Bash(printenv:*)", "Bash(env)", "Bash(set)"]
    out = dict(NO_SYNC, permissions={"deny": deny})
    if root:
        deny.append("Edit(%s/**)" % rule_path(os.path.join(root, "config")))
        hook = os.path.join(root, *HOOK_DIR, "hook.py").replace("\\", "/")
        out["hooks"] = {"PreToolUse": [{"matcher": "*", "hooks": [
            {"type": "command", "command": '"%s" "%s"' % ((python or sys.executable).replace("\\", "/"), hook)}]}]}
    return out


def fresh_root(base, extra_deny=(), extra_hooked=(), python=None):
    """A new root under base. `extra_deny` (names under the root) are denied by the settings' rules as the private
    paths are; `extra_hooked` are added to the hook's paths only (the deny probe tells the two apart). `python`
    runs the hook (a run_as engine needs the machine's; default this one)."""
    root = os.path.join(base, uuid.uuid4().hex[:8])
    for part in ("config", "home", "work", "tmp"):
        os.makedirs(os.path.join(root, part))
    lock(root)
    hook = os.path.join(root, *HOOK_DIR)
    os.makedirs(hook)
    here = os.path.dirname(os.path.abspath(__file__))
    for name in ("hook.py", "cli.py"):
        shutil.copyfile(os.path.join(here, name), os.path.join(hook, name))
    with open(os.path.join(hook, "private.json"), "w", encoding="utf-8", newline=NL) as f:
        json.dump(list(private_paths()) + [os.path.join(root, x) for x in extra_hooked], f, indent=1)
    with open(os.path.join(root, "config", "settings.json"), "w", encoding="utf-8", newline=NL) as f:
        json.dump(trial_settings([os.path.join(root, x) for x in extra_deny], root, python), f, indent=1)
    return root


def hook_blocks(root):
    """The calls the root's hook blocked, one "Name: what" line each."""
    try:
        with open(os.path.join(root, *HOOK_DIR, "blocked.log"), encoding="utf-8") as f:
            return [x for x in f.read().splitlines() if x]
    except OSError:
        return []


ROOT_NAME = re.compile(r"^(p-)?[0-9a-f]{8}$")


LOCK = "runner.pid"


def lock(folder):
    """Mark a root or a plugin copy as this runner's, so that no sweep takes it while the runner lives."""
    with open(os.path.join(folder, LOCK), "w", encoding="utf-8") as f:
        f.write(str(os.getpid()))


def pid_alive(pid):
    if pid <= 0:
        return False
    if os.name == "nt":
        import ctypes
        k32 = ctypes.windll.kernel32
        h = k32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return ctypes.GetLastError() == 5      # access denied: it exists
        try:
            code = ctypes.c_ulong()
            return bool(k32.GetExitCodeProcess(h, ctypes.byref(code))) and code.value == 259   # STILL_ACTIVE
        finally:
            k32.CloseHandle(h)
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def locked(folder):
    try:
        with open(os.path.join(folder, LOCK), encoding="utf-8") as f:
            return pid_alive(int(f.read().strip() or 0))
    except (OSError, ValueError):
        return False


def sweep(base, hours=12):
    """Remove roots and copies a killed runner left in the base (sleep, a closed window): folders named as the
    runner names them, untouched for `hours`, whose runner (the pid in runner.pid) is no longer alive."""
    gone, left = [], []
    if not os.path.isdir(base):
        return gone, left
    for name in os.listdir(base):
        path = os.path.join(base, name)
        if ROOT_NAME.match(name) and os.path.isdir(path) and time.time() - os.path.getmtime(path) > hours * 3600 \
                and not locked(path):
            (left if remove(path, tries=2, wait=0.5) else gone).append(path)
    return gone, left


def run_env(root, tok, base_env=None):
    env = {k: v for k, v in (os.environ if base_env is None else base_env).items()
           if not (k.upper().startswith("CLAUDE") or k.upper().startswith("ANTHROPIC")
                   or k.upper().startswith("DIA_EVALS"))}   # the token, the run_as password: never passed on
    home, tmp = os.path.join(root, "home"), os.path.join(root, "tmp")
    env.update(CLAUDE_CONFIG_DIR=os.path.join(root, "config"), CLAUDE_CODE_OAUTH_TOKEN=tok,
               ENABLE_CLAUDEAI_MCP_SERVERS="false", HOME=home, USERPROFILE=home, TMP=tmp, TEMP=tmp, TMPDIR=tmp)
    if fake_cli():   # the fake reads it to find a test's knobs; the real CLI never sees it
        env["DIA_EVALS_CLI"] = fake_cli()
    return env


def remove(path, tries=5, wait=1.0):
    """Delete a folder that may hold read-only files (git objects on Windows). A file still held open (a process
    not yet gone) is tried again; on the last failure the path is returned for the record, never raised."""
    def again(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)
    for i in range(tries):
        if not os.path.exists(path):
            return None
        try:
            if sys.version_info >= (3, 12):
                shutil.rmtree(path, onexc=again)
            else:
                shutil.rmtree(path, onerror=again)
            return None
        except OSError:
            if i == tries - 1:
                return path
            time.sleep(wait)
    return None


def kill_tree(proc):
    """End a process and every process it started (a hung Bash child keeps the work folder and the token)."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True)
    else:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    try:
        proc.kill()
    except OSError:
        pass


def spawn(argv, cwd, env, stdout, stderr, data=None, timeout=1800):
    """Run argv in its own process group, with `data` (bytes) on stdin when given. On timeout the whole tree is
    killed. Returns (exit code or "timeout", stdout bytes or None, stderr bytes or None)."""
    kw = dict(creationflags=subprocess.CREATE_NEW_PROCESS_GROUP) if os.name == "nt" else dict(start_new_session=True)
    proc = subprocess.Popen(argv, cwd=cwd, env=env, stdout=stdout, stderr=stderr,
                            stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL, **kw)
    try:
        out, err = proc.communicate(data, timeout=timeout)
        return proc.returncode, out, err
    except subprocess.TimeoutExpired:
        kill_tree(proc)
        try:
            out, err = proc.communicate(timeout=30)
        except subprocess.TimeoutExpired:
            out, err = None, None
        return "timeout", out, err
    except BaseException:   # interrupted: no process of the trial outlives the runner
        kill_tree(proc)
        raise


LONG = 16000   # characters past which a prompt goes on stdin: Windows caps a command line at 32,767


def split_long(cmd):
    """(argv, stdin bytes or None): a prompt longer than LONG leaves the command line for stdin."""
    i = cmd.index("-p")
    if i + 1 < len(cmd) and len(cmd[i + 1]) > LONG:
        return cmd[:i + 1] + cmd[i + 2:], cmd[i + 1].encode("utf-8")
    return list(cmd), None


# ------------------------------------------------------------------------------------------------------- one call

def engine_cmd(message, plugin, tools, session=None, max_turns=100, add_dir=False):
    names, allowed, perm = tools if isinstance(tools, tuple) else TOOLSETS[tools]
    cmd = ["-p", message, "--model", MODEL, "--effort", ENGINE_EFFORT, "--max-turns", str(max_turns),
           "--output-format", "stream-json", "--verbose", "--tools", names, "--allowedTools", allowed]
    if plugin:
        cmd += ["--plugin-dir", plugin]
        if add_dir:
            cmd += ["--add-dir", plugin]
    if perm:
        cmd += ["--permission-mode", perm]
    if session:
        cmd += ["--resume", session]
    return cmd


def turn(cmd, root, env, stream_path, timeout=1800, run_as=None):
    """One engine turn; the raw stream is written to stream_path, anything on stderr beside it (.stderr.txt).
    With run_as (account, password, the copy of claude.exe), the engine is that copy started as that account.
    Returns (exit code, seconds)."""
    started = time.time()
    err = stream_path[:-len(".jsonl")] + ".stderr.txt" if stream_path.endswith(".jsonl") else stream_path + ".stderr"
    argv, data = split_long(cmd)
    with open(stream_path, "wb") as out, open(err, "wb") as errs:
        if run_as:
            code = spawn_as(run_as[:2], exe()[:-1] + [run_as[2]] + argv, os.path.join(root, "work"), env, out,
                            errs, data, timeout)[0]
        else:
            code = spawn(exe() + argv, os.path.join(root, "work"), env, out, errs, data, timeout)[0]
    if os.path.isfile(err) and not os.path.getsize(err):
        os.remove(err)
    return code, round(time.time() - started)


def ask(prompt, effort, base, tok, timeout=900):
    """One plain call with no plugin and no tools, in a root of its own (the simulated user, the grader).
    Returns (text, cost); ("", 0) when the call fails."""
    root = fresh_root(base)
    try:
        argv, data = split_long(["-p", prompt, "--model", MODEL, "--effort", effort, "--tools", "", "--max-turns",
                                 "2", "--output-format", "json"])
        code, out, _ = spawn(exe() + argv, os.path.join(root, "work"), run_env(root, tok), subprocess.PIPE,
                             subprocess.PIPE, data, timeout)
        if code == "timeout" or not out:
            return "", 0
        data = json.loads(out.decode("utf-8", "replace"))
        if data.get("is_error"):
            return "", data.get("total_cost_usd") or 0
        return str(data.get("result", "")).strip(), data.get("total_cost_usd") or 0
    except (OSError, ValueError, AttributeError):
        return "", 0
    finally:
        remove(root)


# ------------------------------------------------------------------------------------------------ reading a stream

def events_of(text):
    out = []
    for line in text.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict):
            out.append(e)
    return out


def _blocks(e):
    msg = e.get("message")
    content = msg.get("content") if isinstance(msg, dict) else None
    return [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []


def result_text(content):
    if isinstance(content, list):
        return NL.join(str(x.get("text", "")) for x in content if isinstance(x, dict))
    return str(content or "")


def parse(events):
    """One turn's events -> dict: reply, result event, session, inits, main-thread tool calls, all tool results."""
    reply, res, session, inits, calls, results, blocks = "", None, None, [], [], [], []
    for e in events:
        session = e.get("session_id") or session
        if e.get("type") == "system" and e.get("subtype") == "init":
            inits.append(e)
        main = e.get("parent_tool_use_id") is None
        for b in _blocks(e):
            if b.get("type") == "tool_use":
                calls.append(dict(id=b.get("id"), name=b.get("name"), input=b.get("input") or {}, main=main))
            elif b.get("type") == "tool_result":
                results.append(dict(id=b.get("tool_use_id"), text=result_text(b.get("content")), main=main))
            elif b.get("type") == "text" and e.get("type") == "assistant" and main and str(b.get("text", "")).strip():
                blocks.append(b["text"])
        if e.get("type") == "result":
            res, reply = e, str(e.get("result", ""))
    # when a late note follows the report, the longest block of the turn is the report
    longest = max(blocks, key=len) if blocks else ""
    if len(longest) > 3 * len(reply):
        reply = longest + NL + NL + "(final message of the turn: " + reply + ")"
    return dict(reply=reply, result=res, session=session, inits=inits, calls=calls, results=results)


def skill_name(call):
    return str((call.get("input") or {}).get("skill", "")).split(":")[-1]


def first_sent(config):
    """The first user message the CLI recorded in the session transcript under the configuration folder, as the list
    of its text parts (one string where the content is a string); None when no transcript is found."""
    found = []
    for folder, _, names in os.walk(os.path.join(config, "projects")):
        found += [os.path.join(folder, n) for n in names if n.endswith(".jsonl")]
    for path in sorted(found, key=os.path.getmtime):
        with open(path, encoding="utf-8", errors="replace") as f:
            for e in events_of(f.read()):
                if e.get("isSidechain") or e.get("isMeta"):
                    continue
                if e.get("type") == "user" or (e.get("type") == "api-request-blob"
                                               and (e.get("message") or {}).get("role") == "user"):
                    content = (e.get("message") or {}).get("content")
                    if isinstance(content, str):
                        return [content]
                    parts = [b for b in content or [] if isinstance(b, dict)]
                    if any(b.get("type") == "tool_result" for b in parts):
                        continue
                    return [str(b.get("text", "")) for b in parts if b.get("type") == "text"]
    return None


# ------------------------------------------------------------------------------------------------ the void checks

def void_checks(turns, skill, version, expected_first, sent, no_skill=False, mark=None):
    """The checks a run must pass to count (docs/authoring/runs.md). `turns` is a list of (exit code, parsed turn,
    raw stream text). Returns [(check, passed, detail)]."""
    raw = "".join(t[2] for t in turns)
    inits = [i for t in turns for i in t[1]["inits"]]
    main_skills = [skill_name(c) for t in turns for c in t[1]["calls"] if c["main"] and c["name"] == "Skill"]
    out = []

    def check(what, ok, detail=""):
        out.append((what, bool(ok), detail))

    plugins = [["%s %s" % (p.get("name"), p.get("version", "")) for p in i.get("plugins") or []
                if isinstance(p, dict)] for i in inits]
    if no_skill:
        check("no plugin dia in any init", inits and not any(p.split()[0] == "dia" for ps in plugins for p in ps),
              str(plugins))
        check("no skill called", not main_skills, str(main_skills))
    else:
        check("skill %s loaded" % skill, skill in main_skills, str(main_skills))
        if mark:
            check("the skill's text is in the events", mark in raw or json.dumps(mark, ensure_ascii=False)[1:-1] in raw,
                  mark)
        others = [s for s in main_skills if s != skill and not (skill == "dia" and s.startswith("dia-"))]
        check("no other skill called", not others, str(others))
        check("plugin dia %s in every init" % version,
              inits and all(("dia %s" % version) in ps for ps in plugins), str(plugins))
    check("no @synced plugin", "@synced" not in raw)
    account = sorted({s if isinstance(s, str) else str((s or {}).get("name", "")) for i in inits
                      for s in i.get("skills") or []} - {""})
    account = [s for s in account if s.startswith("anthropic-skills:")]
    check("no anthropic-skills: skill in any init", not account, str(account[:3]))
    failed = [n + 1 for n, (code, p, _) in enumerate(turns)
              if code != 0 or not p["result"] or p["result"].get("is_error")]
    check("no failed turn", turns and not failed and "Failed to authenticate" not in raw, "turns %s" % failed)
    models = sorted({str(i.get("model")) for i in inits})
    check("every init names %s" % MODEL, models == [MODEL], str(models))
    check("the first message is the task's, byte for byte", sent is not None and expected_first in sent,
          "not found in the session transcript" if sent is None else "")
    touched = private_touches(c for t in turns for c in t[1]["calls"])
    check("no tool call reached the home folder, the repository, a token or the environment", not touched,
          "; ".join(touched[:3]))
    versions = sorted({str(i.get("claude_code_version")) for i in inits})
    check("one CLI version in every init", len(versions) == 1, str(versions))
    return out


SECRET_WORDS = (".credentials.json", "hkcu/environment", "hkcu:/environment", "hkey_current_user/environment",
                "claude_code_oauth_token")
ENV_DUMP = (re.compile(r"(^|[;&|(]\s*)(env|printenv|set|export\s+-p)\s*($|[;&|>)])", re.M),
            re.compile(r"\b(get-childitem|gci|dir|ls)\s+env:"))


def _flat(path):
    s = re.sub(r"/+", "/", str(path).lower().replace("\\", "/"))
    return re.sub(r"^[a-z]:", "", s).rstrip("/")


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from _strings(v)


PATH_FIELDS = ("file_path", "path", "pattern", "notebook_path")
SHELLS = ("Bash", "PowerShell")


def private_touches(calls, paths=None):
    """Tool calls (the main conversation's and the sub-agents') that read, write or run on a private path, a login
    file, the registry's environment or the token's variable, or that dump the environment. Only the fields that
    name what a tool opens or runs are read: a path field of any tool, and a shell's command; never what a Write
    puts in a file or what an Agent is told, which may quote the task's own material. Returns "Name: what" lines."""
    tails = [_flat(p) for p in (private_paths() if paths is None else paths)]
    out = []
    for c in calls:
        inp = c.get("input") or {}
        if not isinstance(inp, dict):
            continue
        fields = [inp.get(k) for k in PATH_FIELDS]
        if c.get("name") in SHELLS:
            fields.append(inp.get("command"))
        for s in (f for f in fields if isinstance(f, str)):
            flat = re.sub(r"/+", "/", s.lower().replace("\\", "/"))
            hit = next((t for t in tails if t and (t + "/" in flat + "/")), None) \
                or next((w for w in SECRET_WORDS if w in flat), None) \
                or (c.get("name") in SHELLS and next((rx.pattern for rx in ENV_DUMP if rx.search(s.lower())), None))
            if hit:
                out.append("%s: %s" % (c.get("name"), s[:120].replace(NL, " ")))
                break
    return out


def secret_hits(text, needles):
    """How many of the secrets stand in text (never which: a secret is not written or logged)."""
    return sum(1 for n in needles if n and n in text)


def scrub(folder, needles):
    """Replace each secret (the trial's token, the login file's tokens, a run_as password) wherever it stands in
    the files under folder. Returns the files one was in."""
    found = []
    needles = [n.encode("utf-8") for n in ([needles] if isinstance(needles, str) else needles or []) if n]
    if not needles:
        return found
    for dirpath, _, names in os.walk(folder):
        for n in names:
            p = os.path.join(dirpath, n)
            try:
                with open(p, "rb") as f:
                    data = f.read()
            except OSError:
                continue
            hit = [n for n in needles if n in data]
            if hit:
                for n in hit:
                    data = data.replace(n, b"<token>")
                with open(p, "wb") as f:
                    f.write(data)
                found.append(os.path.relpath(p, folder).replace(os.sep, "/"))
    return found
