# 명령행 실행 기록

Windows의 Python 3.12.14에서 정상 입력과 오류 입력을 각각 `main.py`로 실행했습니다. 입력을 파이프로 전달했으므로 표준 출력에는 프롬프트와 응답이 찍힙니다.

## 정상 명령

`python -X utf8 -m tests.evidence cli-normal`

### 입력 원문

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

### 표준 출력 원문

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

## 오류 명령

`python -X utf8 -m tests.evidence cli-errors`

### 입력 원문

<!-- evidence:input-errors:start -->

```text
LoOkUp
GeT
KeYs *
quit
```

<!-- evidence:input-errors:end -->

### 표준 출력 원문

<!-- evidence:cli-errors:start -->

```text
mini-redis> (error) ERR unknown command 'LoOkUp'
mini-redis> (error) ERR wrong number of arguments for 'GeT' command
mini-redis> (error) ERR wrong number of arguments for 'KeYs' command
mini-redis> 
```

<!-- evidence:cli-errors:end -->

[README](../README.md) · [자료구조 동작 확인](verification.md)
