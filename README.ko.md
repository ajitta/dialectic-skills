# Dialectic Skills (`dia`)

[English](README.md) | **한국어**

웹사이트: [ajitta.github.io/dialectic-skills](https://ajitta.github.io/dialectic-skills/)

추론과 검토를 위한 스킬 열세 개와, 그 스킬들을 부르는 스킬 `dia` 하나를 담은 플러그인입니다. 스킬 하나하나는 함수입니다. 목적이 하나이고, 건네받은 것으로 일하며, 한 가지를 돌려줍니다. 열세 스킬은 서로를 알지 못합니다. 패키지는 지시문뿐입니다. Markdown, YAML, JSON이고, ChatGPT용 zip에는 목록에 쓰는 그림 두 장이 더 있습니다. 스킬은 이름으로 부를 때만 시작합니다. 메시지의 첫 단어로 쓰거나, 쓰는 앱이 스킬을 고르는 방식으로 고릅니다.

| 스킬 | 목적 | 건넬 것 | 돌려주는 것 | 응답자 필요 |
|---|---|---|---|---|
| `dia-skopos` | 일을 시작하기 전에, 무엇을 요청받았는지와 그것이 어떤 목표를 위한 것인지를 보여 주고, 둘 중 무엇을 요청으로 삼을지 고르게 한다 | 요청(사용자의 말 그대로), 요청이 가리키는 프로젝트나 자료 | 짧은 메시지 하나: 만들 것, 그것이 위하는 것, 답에 따라 만들 것이 달라지는 질문 몇 개, 선택. 진행하라는 말을 들으면 일을 한다 | 필요: 사용자의 말을 기다린다 |
| `dia-techne` | 과제를 그것이 위하는 목표를 위해, 그 분야 최고의 실무자가 하듯 하고, 산출물을 외부 확인에 부친다 | 요청, 그것이 무엇을 위한 것인지에 대한 사용자의 말, 사용자가 준 사실과 한계, 파일과 데이터. `--aim=request`는 요청한 것 자체에 머문다 | 끝낸 일, 그다음에 겨냥한 목표, 이 방법을 택한 이유, 확인한 것 | 불필요 |
| `dia-emend` | 초안을 한 번 검토해, 확인된 것을 고친 수정본 하나를 돌려주고, 의심만 되는 것은 그 옆에 따로 적는다 | 초안 자체(글이나 파일), 기준, 초안의 목표, 대조할 자료 | 수정본 하나, 바꾼 것마다 그 근거, 의심만 되는 것 | 불필요 |
| `dia-ratchet` | 외부 확인으로만 움직이는 라운드로 고쳐서, 어떤 주장이 확인됐는지 사용자가 알게 한다 | 대상(글이나 파일), 기준, 목표, 사용자의 자료. `--max N`은 라운드 상한 | 바로잡은 대상, 바꾼 곳마다의 출처, 확인해 보니 맞았던 것, 가리지 못한 것 | 불필요 |
| `dia-regula` | 모델이 따르는 글(프롬프트, 지시문, 스킬)을 쓰거나 검토해, 모델이 글쓴이의 뜻대로 하게 한다 | 글 자체, 고쳤다면 이전 글, 그 글이 모델에게 시켜야 할 일에 대한 사용자의 말 | 그 글을 따르면 모델이 잘못하게 될 일과 그 원인이 되는 말, 그리고 고친 글 | 불필요 |
| `dia-negative` | 주장, 계획, 글을 그것이 스스로 내세운 기준에 비춘다 | 대상의 말 그대로(설명이 아닌 원문), 대상이 내건 목적 | 말한 대로 하는지, 그렇지 못한 경우, 그 말이 참이 되게 할 문구나 변경 | 불필요 |
| `dia-reductio` | 입장을 그 자신의 약속에 비춘다: 무엇에 기대야 하는지, 그 모두가 함께 참일 수 있는지 | 입장의 말 그대로, 그 주인이 같은 문제에 대해 전에 말하거나 약속한 것, 가리키는 파일, 그 위에 선 것 | 앞뒤가 맞는지, 함께 참일 수 없는 말들, 빠져나갈 길마다의 대가, 그중 택할 길 | 불필요 |
| `dia-warrant` | 결론을 그것을 떠받치는 단계에 비춘다: 단계마다 기대는 논거(warrant)와, 이 경우에 그것이 서는지 | 논증의 말 그대로(결론과 이유), 가리키는 자료, 결론 위에 선 것 | 결론을 어디까지 믿을 수 있는지, 그것이 갈리는 단계, 대신 하거나 보낼 것 | 불필요 |
| `dia-conjecture` | 모든 경우에 대한 주장을 가장 세게 누르는 사례에 비추고, 사례가 통하면 주장을 고친다 | 주장(출처의 말 그대로), 그것이 다루는 기록이나 코드, 그 위에 선 것 | "모든"이 서는지, 그것을 가르는 사례, 실제로 할 수 있는 주장, 그래서 달라지는 것 | 불필요 |
| `dia-counterplan` | 계획을, 반대 가정에서 나오는 계획에 같은 사실 위에서 비춘다 | 계획의 글, 수치와 파일, 계획의 목표, 가정을 가르는 사용자의 말 | 택할 길, 나란히 놓은 계획과 대안 계획, 선택을 바꿀 만한 것 | 불필요 |
| `dia-adjudicate` | 대상에 대한 보고들을 증거로 판정하고, 대상 자체의 주장을 확인하고, 결론에서 무엇이 남는지 판단한다 | 대상, 보고 전문, 둘이 가리키는 출처, 판정의 목표에 대한 사용자의 말 | 결론에서 남는 것, 쟁점마다의 판정과 그것을 가르는 근거, 어느 보고도 제기하지 않은 것, 판정에 맞게 고친 대상 | 불필요 |
| `dia-elenchus` | 생각이 딛고 선 개념을 정의, 합의한 전제, 모순, 수정으로 살펴, 답하는 이 자신의 생각 속 갈림을 드러낸다 | 생각(답하는 이의 말 그대로). 대화를 잇는다면 지금까지의 대화나 기록과 새 답 | 메시지마다 질문 하나. 끝에는 정의들, 함께 설 수 없었던 말들, 아직 모르는 것의 기록 | 필요(사람이든 에이전트든). 없으면 첫 질문만 준다 |
| `dia-quaestio` | 생각의 주인이 그것을 또렷이 볼 때까지 묻고, 선택지를 키워 고르도록 돕는다 | 생각(주인의 말 그대로)과 그 목적. `stress`는 더 세게 시험하고, `quick`과 `deep`은 길이를 정한다 | 메시지마다 질문 하나. 끝에는 가장 위험한 가정, 지금 정할 수 있는 것, 다음 한 걸음을 담은 기록 | 필요 |

## 목차

- [설치](#설치)
- [스킬 시작하기](#스킬-시작하기)
- [`dia`: 맞는 스킬 하나, 또는 패널](#dia-맞는-스킬-하나-또는-패널)
- [스킬을 에이전트에게 맡기기](#스킬을-에이전트에게-맡기기)
- [문제 해결](#문제-해결)
- [저장소 구성](#저장소-구성)
- [개발](#개발)
- [라이선스](#라이선스)

## 설치

어디에 설치하느냐가 dia가 보이는 곳을 정합니다. 웹(claude.ai, chatgpt.com)에서 한 설치는 계정에 저장되어 웹과 모바일 앱에 나타납니다. 데스크톱 앱에서 한 설치는 그 컴퓨터에만 남습니다.

### Claude Code

```
/plugin marketplace add ajitta/dialectic-skills
/plugin install dia@dialectic-skills
```

- 업데이트: `/plugin marketplace update dialectic-skills` 뒤에 플러그인을 업데이트합니다(또는 마켓플레이스의 자동 업데이트를 켭니다).
- 제거: `/plugin uninstall dia@dialectic-skills`.
- claude.ai에서 추가한 플러그인은 같은 계정으로 로그인하면 Claude Code에도 동기화됩니다. 명령줄에서 한 번 더 설치하지 마세요.

### claude.ai 웹, Claude 데스크톱, 모바일

1. Settings › Capabilities에서 **Code execution and file creation**을 켭니다. 스킬에 필요합니다.
2. Customize › Plugins › Add › Add marketplace에 `ajitta/dialectic-skills`를 넣습니다.
3. Customize › Plugins에서 Discover를 열고 `dia`(Dialectic Skills)를 골라 Add를 누릅니다.
4. 메시지 칸에 `/dia`를 칩니다. 항목 열네 개(스킬 열세 개와 `dia:dia`)가 보여야 합니다.

Claude의 모든 앱은 저장소 `ajitta/dialectic-skills`를 같은 방법으로 추가하며, zip은 필요하지 않습니다. Claude 데스크톱은 그 컴퓨터에만 설치합니다. 모바일 앱에서는 그곳에서 추가하거나, claude.ai에서 한 설치가 계정을 통해 닿게 하세요. 모바일의 `/` 메뉴는 플러그인 스킬을 보여 주지 않으니, 메시지를 스킬 이름으로 시작하세요.

업데이트하려면 Customize › Plugins에서 Check for updates를 누르거나, 그곳에서 Sync automatically를 켭니다.

### Codex와 ChatGPT

```
codex plugin marketplace add ajitta/dialectic-skills
codex plugin add dia@dialectic-skills
```

웹과 모바일의 ChatGPT에는 최신 릴리스의 [`dialectic-skills-openai.zip`](https://github.com/ajitta/dialectic-skills/releases/latest/download/dialectic-skills-openai.zip)을 chatgpt.com에서 올립니다. ChatGPT 데스크톱 앱에서는 마켓플레이스 `ajitta/dialectic-skills`를 추가하고 플러그인 목록에서 `dia`를 설치합니다. 이 설치는 그 컴퓨터에만 남습니다.

올린 zip은 스스로 업데이트되지 않으니, 릴리스가 나올 때마다 새 zip을 다시 올리세요. 마켓플레이스로 한 설치는 마켓플레이스를 통해 업데이트됩니다.

## 스킬 시작하기

메시지를 스킬 이름으로 시작합니다: `dia-reductio 재택근무는 언제나 생산성을 높인다.` 스킬의 방법을 말로만 청하는 메시지("귀류법으로 따져 줘")는 어떤 스킬도 시작하지 않습니다.

각 서비스가 스킬을 고르는 방식으로도 고를 수 있습니다.

| 서비스 | 문법 | 예 |
|---|---|---|
| claude.ai, Claude 데스크톱, Claude Code | `/dia:dia-<x>` | `/dia:dia-reductio` |
| Codex | `$dia:dia-<x>` 뒤에 공백 | `$dia:dia-skopos 백업 스크립트를 써 줘` |
| ChatGPT | `@`를 치고 스킬을 고른다 | `@dia-negative` |

이름 뒤에 오는 것이 스킬이 일하는 재료입니다. 주장, 계획, 초안, 파일 경로, 그것이 무엇을 위한 것인지에 대한 여러분의 말입니다. 스킬마다 필요한 것은 맨 위의 표에 있습니다. 몇몇 스킬은 요청에서 옵션을 읽습니다.

- `--aim=request` (`dia-techne`): 요청 뒤의 목표를 위해 일하지 않고 요청한 것 자체에 머뭅니다.
- `--max N` (`dia-ratchet`): 라운드 상한. 주지 않으면 출처로 가릴 수 있는 것이 더 나오지 않을 때까지 돕니다.
- `stress`, `quick`, `deep` (`dia-quaestio`): 생각을 더 세게 시험하거나, 대화의 길이를 정합니다.

`dia-skopos`, `dia-elenchus`, `dia-quaestio`는 대화를 합니다. 묻고 답을 기다립니다. 나머지 열 개는 한 번의 답으로, 쉬운 말로 일합니다(`dia-ratchet`은 주제만 주면 먼저 어느 글인지 묻습니다).

- **답과 완성된 결과물이 먼저 옵니다.** `dia-negative`, `dia-reductio`, `dia-warrant`, `dia-conjecture`, `dia-counterplan`, `dia-adjudicate`는 물은 것에 대한 답과 그것이 지금 하려는 일에 무엇을 뜻하는지로 시작하고, 다음에 필요한 것(고친 문구, 수치, 보낼 메시지)을 바로 쓸 수 있게 건넵니다. `dia-techne`과 `dia-ratchet`은 끝낸 일이나 고친 글을 먼저 줍니다. `dia-emend`는 그대로 쓸 수 있는 수정본을 주되 여러분만 정할 수 있는 곳은 눈에 띄게 비워 두고, 그 옆에 바꾼 근거와 의심만 되는 것을 적습니다. `dia-regula`는 그 글을 따르면 모델이 무엇을 잘못하게 되는지 말한 뒤 고친 글을 줍니다.
- **아직 열린 것이 있어도 나머지를 미루지 않습니다.** 열린 것은 그것이 걸린 단계나 문장 안에 조건으로 들어가거나("그사이 입금했다면 명단에서 뺀다"), 모델이 따를 글에서는 표시한 빈칸으로 남거나, 여러분이 확인할 것으로 이름을 들어 적힙니다. 답이 질문 목록으로 끝나지 않습니다.
- **방법은 물을 때만 설명합니다.** 다만 바꾼 근거는 `dia-techne`, `dia-emend`, `dia-ratchet`의 답에 남고, 확인한 것은 `dia-techne`와 `dia-ratchet`의 답에 남습니다. 여러분이 믿고 쓰는 바탕이기 때문입니다.

## `dia`: 맞는 스킬 하나, 또는 패널

`dia`는 다른 스킬들을 부르는 스킬입니다.

- **`dia`만 쓰면** 열세 스킬을 한 줄씩 보여 줍니다. 그때부터 대화가 끝날 때까지 위의 표와, 에이전트에게 일을 맡기는 규칙을 따릅니다.
- **`dia` 뒤에 스킬 이름을 쓰거나, 표의 한 행이 말하는 일을 요청하면** 그 스킬을 돌리고 어느 스킬인지와 이유를 한 줄로 말합니다.
- **`dia` 뒤에 대상을 쓰면**(`dia docs/plan.md`, 또는 `dia`와 붙여 넣은 주장) 여러분이 알고 싶은 것과 그 대상에서 가장 문제가 될 결함에 맞는 스킬 하나를 돌리고, 어느 스킬인지와 이유를 한 줄로 말합니다. 고쳐 달라고 하지 않았다면 파일은 그대로 두고, 고칠 내용은 답에 씁니다.
- **대상과 함께 비평가를 지정하거나 독립된 비평가를 청하면**(`dia docs/plan.md 비평가는 dia-counterplan, dia-warrant, 보안 검토자`) 독립된 에이전트들이 대상을 비판하고 별도의 에이전트가 그 보고들을 판정합니다. 세션이 대상, 대상이 가리키는 출처, 여러분이 그에 대해 한 말을 모두 모으고, 여러분이 지정한 비평가를 쓰거나, 지정하지 않았으면 이 대상에서 가장 문제가 될 결함의 종류마다 하나씩 셋까지 고르고(맞는 dia 스킬이 있으면 그것, 없으면 그때 맞게 지시한 에이전트), 서로 떨어뜨려 시작한 뒤, 대상과 출처와 여러분의 말과 돌아온 보고의 전문을 별도 에이전트의 `dia-adjudicate`에게 건넵니다. 여러분은 판정자의 답을 전문 그대로 받고, 그 뒤에 누가 무엇을 살폈는지를 한두 줄로 받습니다. 비평가들의 보고는 청하면 볼 수 있습니다. 여러분이 답한 말은 그대로 판정자에게 가고, 판정자의 다음 답도 전문 그대로 여러분에게 옵니다.

패널은 서로의 작업도 여러분의 대화도 보지 않은 비평가들과, 비판을 직접 쓰지 않은 판정자가 필요할 때 청하세요. 요청 열두 개로 재 보니 스킬 하나보다 시간과 비용이 다섯 배쯤 들었고, 찾아낸 것은 비슷했습니다. 비평가만 지정하고 대화 어디에도 대상이 없으면 `dia`가 대상을 묻습니다. 에이전트를 시작할 수 없는 곳에서는 그렇게 말하고, 직접 한 비판을 자기 것으로 밝혀 내놓습니다. 한 대화 안에서 만든 비판들은 서로 독립이 아니기 때문입니다. 다시 시도해도 보고를 내지 못한 비평가가 있으면, 판정자는 돌아온 보고로 판정하고 답은 어느 비평가가 빠졌는지, 그래서 어떤 종류의 결함을 아무도 살피지 않았는지 말합니다.

## 스킬을 에이전트에게 맡기기

에이전트는 여러분의 대화를 전혀 보지 못합니다. 건네받지 못한 것은 추측으로 채우고, 그 추측은 발견처럼 보이며 돌아옵니다. `dia`가 이 규칙들을 갖고 있고, 손으로 맡길 때도 따를 만합니다.

- 에이전트에게 출처 자체를 건넵니다(대상의 경로나 전문, 대상이 기대는 파일). 요약은 건네지 않습니다.
- 대화에만 있는 것은 말 그대로, 누구의 말인지 표시해서 넣습니다. 대상의 목적, 여러분이 말한 사실, 여러분이 정한 한계가 그렇습니다. 여러분이 쓰지 않은 말을 여러분의 이름으로 넣지 않습니다.
- 대상에 대한 세션 자신의 견해는 주지 않습니다.
- 지시문의 첫 줄에 스킬 이름만 쓰고, 스킬의 답 전체를 마지막 메시지로 달라고 합니다.
- 답할 사람이 없을 때는 질문에 답할 사람이 없다고 알립니다. 답할 사람이 있을 때(대화를 하는 스킬, 또는 여러분이 답할 수 있는 `dia` 실행의 판정자)는 그렇게 알리지 않습니다. 답이 올 때마다 그 말 그대로 건네고, 에이전트가 이어서 하는 말은 전문 그대로 돌려줍니다.
- 보고는 전문 그대로 넘깁니다.

## 문제 해결

- **스킬이 시작되지 않았다.** 말로만 한 요청은 dia 스킬을 시작하지 않습니다. 메시지를 스킬의 전체 이름으로 시작하세요.
- **`dia` 뒤에 글을 썼더니 예상과 다른 일이 일어났다.** `dia` 뒤에 대상을 쓰면 맞다고 본 스킬 하나를 돌립니다. 스킬을 직접 고르려면 그 스킬의 이름으로 메시지를 시작하고, 에이전트 여럿이 비판하고 다른 하나가 판정하게 하려면 독립된 비평가를 청하세요.
- **`dia`로 시작했는데 스킬 없이 답했다.** `dia` 바로 뒤에 "선생님이", "코치님이" 같은 호칭이 오면 Dia라는 사람 이야기로 읽힐 때가 있습니다. 요청을 먼저 쓰고 나머지를 뒤에 쓰거나, 스킬을 직접 고르세요. Claude에서는 `/dia:dia`입니다.
- **마켓플레이스를 추가할 때 `Repository not found`가 나온다.** 철자를 확인하세요: `ajitta/dialectic-skills`.
- **스킬이 모두 두 번씩 보인다.** 플러그인이 두 경로로 설치돼 있습니다(예: 업로드와 마켓플레이스). 하나를 지우세요.
- **한 기기에서는 되는데 다른 기기에서는 안 된다.** 데스크톱 설치는 그 컴퓨터에만 남고, 웹 설치는 계정에 저장되어 모바일 앱에 닿습니다.
- **claude.ai에서 Skills 항목이 없거나 회색이다.** Settings › Capabilities › Code execution and file creation을 켜세요.

## 저장소 구성

```
skills/<skill>/                 source: plain skills (SKILL.md, references/, agents/openai.yaml)
plugin-manifest.json            source for the plugin manifests (Claude's, and the one in the OpenAI zip)
packaging/plugin-README.md      source for plugins/dia/README.md
packaging/openai/               OpenAI directory listing fields and images
.claude-plugin/marketplace.json marketplace "dialectic-skills" -> ./plugins/dia
plugins/dia/                    generated, shipped
releases/dialectic-skills-openai.zip
                                generated, OpenAI directory upload
tools/package.py                validate and build (developer-only)
tools/evals/                    run, grade and report trials of the eval suite (developer-only)
tests/                          developer-only
upstream/                       material the seven original skills were rebuilt from; never shipped
docs/spec.md                    the package rules
docs/handoff.md                 the current state and what is open
docs/authoring/                 how a skill text is written, judged and tried
docs/site/                      the project page's design records
site/                           the project page (GitHub Pages); never shipped
```

## 개발

```bash
python tools/package.py            # validate, write plugins/dia/ and the OpenAI zip
python tools/package.py --check    # validate; fail if the committed output lags the source or a version was not bumped
python -m unittest discover -s tests -v
claude plugin validate --strict plugins/dia
claude plugin validate --strict .   # the marketplace
```

`skills/`를 고치고, 생성된 결과물은 손대지 않습니다. 배포되는 파일이 바뀌면 `plugin-manifest.json`의 `version`을 더 높은 값으로 올리고, 스킬이 바뀌면 그 스킬의 `metadata.version`도 올립니다. `README.md`가 바뀌면 같은 커밋에서 이 `README.ko.md`도 고칩니다. 테스트가 같은 구조인지 확인합니다.

## 라이선스

MIT
