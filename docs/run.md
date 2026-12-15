# 명령행 실행 기록

Windows에서 Python 3.12.14로 `main.py`를 실행해 얻은 기록입니다. 아래 재현 명령은 고정 입력을 `main.py`에 전달하고 프로그램의 표준 출력을 그대로 내보냅니다.

```text
python -X utf8 -m tests.evidence cli
```

## 입력

<!-- evidence:input:start -->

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
LoOkUp
GeT
KeYs *
quit
```

<!-- evidence:input:end -->

## 표준 출력 원문

입력을 파이프로 전달했기 때문에 프롬프트와 응답만 표준 출력에 남습니다.

<!-- evidence:cli:start -->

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
mini-redis> (error) ERR unknown command 'LoOkUp'
mini-redis> (error) ERR wrong number of arguments for 'GeT' command
mini-redis> (error) ERR wrong number of arguments for 'KeYs' command
mini-redis> 
```

<!-- evidence:cli:end -->

[README](../README.md) · [자료구조 동작 확인](verification.md)
