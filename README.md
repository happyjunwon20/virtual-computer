# Virtual computer

## 실행 환경
일반 CPython 3.13(Windows x86-64, 64비트, GIL 사용 버전).

## 실행
세 파일을 같은 폴더에 놓고 터미널에서:

```powershell
py -3.13 main.py
```

또는 Python 3.13이 기본 Python이라면 `python main.py`로 실행한다.

## 사용
```python
import mem_rom as rom

print(rom.plus("0011", "0010"))
rom.storeitem("101", ["main disc", "normal files", "example"])
print(rom.getthing(["main disc", "normal files", "example"]))
```

앞쪽 0은 부호를 나타내므로 이진수는 문자열로 전달한다.

## 참고
두 모듈의 원본 Python 코드를 수정하지 않고 3.13 바이트코드로 변환하여 Windows용 네이티브 확장 모듈에 내장했다. Cython으로 모든 함수 본체를 네이티브 코드로 변환한 것은 아니다. 코드 및 내장된 데이터는 역분석으로 복구할 수 있으며 암호화되지 않았다. Windows에서 실제 실행하는 검증은 하지 못했다. Linux CPython 3.13에서 PE의 네이티브 초기화 루틴을 ABI 브리지로 실행해 저장, 같은 깊이에서의 이동, 삭제와 900개 이진수 조합의 산술/비교 연산을 확인했다.

원본의 이동 함수는 깊이가 다른 경로를 이동하는 경우 잘못 동작할 수 있다. main.py는 간단한 실행 예제이며 완성된 운영체제나 명령어 인터페이스는 아니다. 원본과 동일하게 프로그램 종료 시 메모리 내용 변경은 유지되지 않는다.
