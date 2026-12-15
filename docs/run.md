# 명령행 실행 기록

Windows의 Python 3.12.14에서 `main.py`를 실행한 기록입니다. 입력을 파이프로 전달했으므로 아래 표준 출력에는 프롬프트와 응답이 표시됩니다. 입력 원문은 각 실행 아래에서 펼쳐 복사할 수 있습니다.

[정상 명령](#정상-명령) · [오류 명령](#오류-명령) · [빠른 시작](../README.md#빠른-시작)

## 정상 명령

빈 저장소부터 시작해 `SET`, `GET`, `EXISTS`, `KEYS`, `DBSIZE`, `DEL`을 확인합니다. `river`를 지운 첫 번째 `DEL`은 `1`, 다시 시도한 `DEL`은 `0`, 이어지는 `GET`은 `(nil)`을 반환합니다.

```sh
python -X utf8 -m tests.evidence cli-normal
```

### 표준 출력

<!-- evidence:cli-normal:start -->

```text
mini-redis> (integer) 0
mini-redis> (empty array)
mini-redis> OK
mini-redis> "Seoul"
mini-redis> OK
mini-redis> "Seoul Central"
mini-redis> (integer) 1
mini-redis> (integer) 0
mini-redis> OK
mini-redis> 1. "station"
2. "river"
mini-redis> (integer) 2
mini-redis> (integer) 1
mini-redis> (integer) 0
mini-redis> (nil)
mini-redis> (integer) 1
mini-redis> 
```

<!-- evidence:cli-normal:end -->

<details>
<summary>정상 명령의 입력 원문</summary>

<!-- evidence:input-normal:start -->

```text
DBSIZE
KEYS
SET station Seoul
get station
SET station "Seoul Central"
GET station
EXISTS station
eXiStS harbor
SET river Han
KEYS
DBSIZE
DEL river
DEL river
GET river
DBSIZE
quit
```

<!-- evidence:input-normal:end -->

</details>

## 오류 명령

`LoOkUp`은 지원하지 않는 명령입니다. 키가 빠진 `GeT`와 불필요한 인자가 붙은 `KeYs *`는 인자 개수 오류입니다. 응답에는 입력한 철자가 그대로 표시됩니다.

```sh
python -X utf8 -m tests.evidence cli-errors
```

### 표준 출력 원문

<!-- evidence:cli-errors:start -->

```text
mini-redis> (error) ERR unknown command 'LoOkUp'
mini-redis> (error) ERR wrong number of arguments for 'GeT' command
mini-redis> (error) ERR wrong number of arguments for 'KeYs' command
mini-redis> 
```

<!-- evidence:cli-errors:end -->

<details>
<summary>오류 명령의 입력 원문</summary>

<!-- evidence:input-errors:start -->

```text
LoOkUp
GeT
KeYs *
quit
```

<!-- evidence:input-errors:end -->

</details>

[README](../README.md) · [자료구조 동작 확인](verification.md)
