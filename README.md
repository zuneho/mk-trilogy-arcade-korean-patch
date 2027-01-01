# 모탈 컴뱃 트릴로지 (아케이드 백포트 rc3) 한글패치

Mortal Kombat Trilogy 아케이드 백포트 rc3 의 비공식 한국어 패치입니다. 게임 원본은 포함하지 않습니다.
rc3 만 지원합니다. rc2 나 다른 판에는 적용되지 않습니다.

![타이틀](docs/images/title.png)

## 적용 방법
1. 아케이드 패치 사이트(arcadepatches.com)의 `mk-trilogy-rc3-kit.zip` 으로 **순정 rc3** 를 만듭니다.
   본인의 `umk3` `mk3` `mk2` `mk` 롬과 플레이스테이션판 디스크가 필요합니다.
   결과 중 `fbneo/mk3trlgy.zip` 이 원본입니다.
2. [Releases](../../releases) 에서 `*_KR_v*.html` 을 내려받아 브라우저로 엽니다.
3. 위의 `mk3trlgy.zip` 을 넣고 받은 파일을 RetroArch 의 `system\fbneo\patched\` 에 넣습니다.
4. 직접 적용하려면 `*_IPS.zip` 을 씁니다 (IPS 도구는 원본 검사를 하지 않습니다).

되돌리기: 원본은 바뀌지 않습니다. 설치 위치에 넣은 패치 파일을 지우면 됩니다.
rc2 를 쓰던 세이브가 있으면 첫 실행에 `CMOS INVALID` 화면이 한 번 나옵니다.

## 해시표
아래 표는 `release.py` 가 `release_manifest.json` 에서 만듭니다. 손으로 고치지 않습니다.

<!-- HASH_TABLE_START -->
아직 배포한 버전이 없습니다.
<!-- HASH_TABLE_END -->

## 한글화한 것
- 오프닝 이야기
- 캐릭터 소개 (rc3 에 새로 생긴 카멜레온, 영어였던 캐멀레온 포함)
- 엔딩 글, 옮겨 온 메뉴·기술 문구

## 함께 들어 있는 변경
- **이지 페이탈리티**: 옮겨 온 rc2 패치에 포함된 기능입니다. 조작이 간단해집니다.

## 그대로 둔 것
- 타이틀 로고, 메뉴 제목, rc3 에 새로 생긴 메뉴와 작은 글꼴 화면, 음성

## 검증 범위
- 확인됨 (창 없는 FBNeo 코어의 데모 화면): 오프닝 이야기, 캐릭터 소개
  (제이드·스콜피온·렙타일·캐멀레온·카멜레온·케이노·소냐·잭스), 카멜레온 초상화의 색 바꾸기
- 미확인: 엔딩 화면, 이지 페이탈리티 입력, 나머지 캐릭터 소개, 실기와 MiSTer

크레딧과 권리는 [RIGHTS.md](RIGHTS.md), 빌드 방법은 [docs/BUILD.md](docs/BUILD.md), 구조는 [docs/TECHNICAL.md](docs/TECHNICAL.md).
