# 모탈 컴뱃 트릴로지 (아케이드 백포트 rc3) 한글패치

Mortal Kombat Trilogy 아케이드 백포트 rc3 의 비공식 한국어 패치입니다. 게임 원본은 포함하지 않습니다.
rc3 만 지원합니다. rc2 나 다른 판에는 적용되지 않습니다.

![타이틀](docs/images/title.png)

## 적용 방법
1. <https://arcadepatches.com/mk-trilogy/> 의 `mk-trilogy-rc3-kit.zip` 으로 **순정 rc3** 를 만듭니다.
   본인의 `umk3` `mk3` `mk2` `mk` 롬과 플레이스테이션판 디스크가 필요합니다.
   결과 중 `fbneo/mk3trlgy.zip` 이 원본입니다.
2. [Releases](../../releases) 에서 `*_KR_v*.html` 을 내려받아 브라우저로 엽니다.
3. 이지 페이탈리티를 원하면 체크하고, 위의 `mk3trlgy.zip` 을 넣으면 패치된 파일을 받습니다.
4. 직접 적용하려면 `*_IPS.zip` 의 `ips/`(한글화만) 또는 `ips_easyfatality/`(한글화 + 이지 페이탈리티) 중
   한 폴더를 씁니다 (IPS 도구는 원본 검사를 하지 않습니다).

rc2 를 쓰던 세이브가 있으면 첫 실행에 `CMOS INVALID` 화면이 한 번 나옵니다.

## 해시표
아래 표는 `release.py` 가 `release_manifest.json` 에서 만듭니다. 손으로 고치지 않습니다.

<!-- HASH_TABLE_START -->
<details>
<summary>해시 펼치기 (원본 · 결과 · 첨부)</summary>

| 항목 | 값 |
| --- | --- |
| 버전 | v1.1 (2027-01-02) |
| 대상 | Mortal Kombat Trilogy / Arcade / arcadepatches.com MK Trilogy 아케이드 백포트 rc3 (FBNeo mk3trlgy.zip) |
| 원본 `mk3trlgy.u54` 크기 | 1,048,576 바이트 |
| 원본 `mk3trlgy.u54` CRC32 | `aecbbf21` |
| 원본 `mk3trlgy.u54` MD5 | `8e1040ffbce682e6914ee31a440a8691` |
| 원본 `mk3trlgy.u54` SHA1 | `abd2d19f1036faaa41c304f95f89a629abb588fe` |
| 원본 `mk3trlgy.u54` SHA256 | `450bc89de0455bcf6f2e85b3799799c7ec1bdb453bdbf6c0930907f8cc5056ea` |
| 원본 `mk3trlgy.u63` 크기 | 1,048,576 바이트 |
| 원본 `mk3trlgy.u63` CRC32 | `51dcecee` |
| 원본 `mk3trlgy.u63` MD5 | `592dc18a2c61a022d5397431398ed44b` |
| 원본 `mk3trlgy.u63` SHA1 | `26420824400aae30f13c90c5dabb46b097ad9271` |
| 원본 `mk3trlgy.u63` SHA256 | `9ea4e12e72b90530629d43489ee91c99037eadcfb3c56f3ef12e8ea7e73eb0a9` |
| 원본 `mk3trlgy.u102` 크기 | 1,048,576 바이트 |
| 원본 `mk3trlgy.u102` CRC32 | `c859b76b` |
| 원본 `mk3trlgy.u102` MD5 | `1105dd811304512de0bb9423d29586f8` |
| 원본 `mk3trlgy.u102` SHA1 | `5e706399e4e68aad8ff3cb6b4d0adad1598486a5` |
| 원본 `mk3trlgy.u102` SHA256 | `4a2508600862c051f3244421433129d699630a7ca8e09b821e0fe5c28e095c24` |
| 원본 `mk3trlgy.u103` 크기 | 1,048,576 바이트 |
| 원본 `mk3trlgy.u103` CRC32 | `12a10d35` |
| 원본 `mk3trlgy.u103` MD5 | `6c0526466b9a1d99ba144dd7fe1b8402` |
| 원본 `mk3trlgy.u103` SHA1 | `f85e74a9a56df99f0d76df4c339a53abd4899458` |
| 원본 `mk3trlgy.u103` SHA256 | `39d3fd81476a3382cd7d5aa7a7525c529e6698794c468707ebed4c688ed4de16` |
| 원본 `mk3trlgy.u104` 크기 | 1,048,576 바이트 |
| 원본 `mk3trlgy.u104` CRC32 | `114f5103` |
| 원본 `mk3trlgy.u104` MD5 | `23a4001ea63c3d2d0d164d1c072c82d6` |
| 원본 `mk3trlgy.u104` SHA1 | `aed7fcc9ec6272948911d7c0d12c28e51384891f` |
| 원본 `mk3trlgy.u104` SHA256 | `ea5b7ccd997bf5c9206df4cad6c47163f7afd7a65ad769d4437fe78dcac99987` |
| 원본 `mk3trlgy.u105` 크기 | 1,048,576 바이트 |
| 원본 `mk3trlgy.u105` CRC32 | `71badbf9` |
| 원본 `mk3trlgy.u105` MD5 | `b15606e166db8e45b2263500fb2c0113` |
| 원본 `mk3trlgy.u105` SHA1 | `b63b721a348089727ad9f4936f1935eb7e0c3127` |
| 원본 `mk3trlgy.u105` SHA256 | `e5c684d756311ee9920299e9442414f58763e1f9adc026f2809763292db337a7` |
| 원본 `umk-u110.bin` 크기 | 1,048,576 바이트 |
| 원본 `umk-u110.bin` CRC32 | `830e74eb` |
| 원본 `umk-u110.bin` MD5 | `3c1698103bbf10d376aba77747e2035c` |
| 원본 `umk-u110.bin` SHA1 | `545b18bbcf86b3a04fa5c4cb7a75484a1ffc0e7b` |
| 원본 `umk-u110.bin` SHA256 | `95e91a814b77ce628a703e9b90ab1224d34ed93f46376d10f4c54cb4cc0c234d` |
| 원본 `umk-u111.bin` 크기 | 1,048,576 바이트 |
| 원본 `umk-u111.bin` CRC32 | `5d732516` |
| 원본 `umk-u111.bin` MD5 | `8b8d86481de226d3de76acd1bf1c7e96` |
| 원본 `umk-u111.bin` SHA1 | `ad981bf46cde680f9b914364b840ee24149df5f1` |
| 원본 `umk-u111.bin` SHA256 | `b0796dec2a486f0b79b63ee5941ddaaea29099eb794f2738b267c3abb86c8cbf` |
| 원본 `umk-u112.bin` 크기 | 1,048,576 바이트 |
| 원본 `umk-u112.bin` CRC32 | `605b769b` |
| 원본 `umk-u112.bin` MD5 | `36a936fbd72aefc01ba4cd406cc0a032` |
| 원본 `umk-u112.bin` SHA1 | `1c28b2935a9fcd46e248b0a6096f6a0316fbbc94` |
| 원본 `umk-u112.bin` SHA256 | `3a5fee6f3d87c290ec364c63a8f7c6954db1ce94b9221f585aa39dd454d7ebc4` |
| 원본 `umk-u113.bin` 크기 | 1,048,576 바이트 |
| 원본 `umk-u113.bin` CRC32 | `283949ee` |
| 원본 `umk-u113.bin` MD5 | `f58c12b7bb842faf8fa59d8ffab4a53a` |
| 원본 `umk-u113.bin` SHA1 | `7a77794628d749a6eca2968b3d47d4391a6c6923` |
| 원본 `umk-u113.bin` SHA256 | `16dceae4215f4ad7a495d021d9cd19eb17478f1e2130dd706bb26bd709e33b6b` |
| 결과 `mk3trlgy.u54` 크기 | 1,048,576 바이트 |
| 결과 `mk3trlgy.u54` CRC32 | `80ede722` |
| 결과 `mk3trlgy.u54` SHA-256 | `68aa80ba98940c5314909d8131f7ff75d614cd1bae0234a47fbd51091ea25a34` |
| 결과 `mk3trlgy.u63` 크기 | 1,048,576 바이트 |
| 결과 `mk3trlgy.u63` CRC32 | `c0b2385e` |
| 결과 `mk3trlgy.u63` SHA-256 | `d14e2e97820656a1e60fb6e3734ed1bcaa09de91824d4409d0e5703abe660c07` |
| 결과 `mk3trlgy.u102` 크기 | 1,048,576 바이트 |
| 결과 `mk3trlgy.u102` CRC32 | `21fb7547` |
| 결과 `mk3trlgy.u102` SHA-256 | `54b281d5379e326ca1877404ec06b03700ca35806722537e08cdc25a5592b0fb` |
| 결과 `mk3trlgy.u103` 크기 | 1,048,576 바이트 |
| 결과 `mk3trlgy.u103` CRC32 | `31fd0e39` |
| 결과 `mk3trlgy.u103` SHA-256 | `0a19036d921840c249e94d372faffa1f45ec48a833cb02de67136edd3c552c27` |
| 결과 `mk3trlgy.u104` 크기 | 1,048,576 바이트 |
| 결과 `mk3trlgy.u104` CRC32 | `48b6000c` |
| 결과 `mk3trlgy.u104` SHA-256 | `9875dbbc042f8f329a8f6e9349e3f2c373e31d962d40a483021a4bd57252afb1` |
| 결과 `mk3trlgy.u105` 크기 | 1,048,576 바이트 |
| 결과 `mk3trlgy.u105` CRC32 | `e89de692` |
| 결과 `mk3trlgy.u105` SHA-256 | `1094c71e4dfd3210b4bc629481ae2434fd9a6d2bfa24f1c6d78f9297c123bd70` |
| 결과 `umk-u110.bin` 크기 | 1,048,576 바이트 |
| 결과 `umk-u110.bin` CRC32 | `7e1951a0` |
| 결과 `umk-u110.bin` SHA-256 | `54713554aec6fcf8b2b1afb1edf15e5ba5bf8042f548c6a7b6ff0d36daaa801f` |
| 결과 `umk-u111.bin` 크기 | 1,048,576 바이트 |
| 결과 `umk-u111.bin` CRC32 | `b1b9d8b1` |
| 결과 `umk-u111.bin` SHA-256 | `835436e5d82482fe4f0ff04f4ce59027e5e11bb10a8599f17f1161963a052c43` |
| 결과 `umk-u112.bin` 크기 | 1,048,576 바이트 |
| 결과 `umk-u112.bin` CRC32 | `77e8c0d5` |
| 결과 `umk-u112.bin` SHA-256 | `d6a579d2c71c79a45f2e43d7790c4482e9db63217b1e0dc3958708a050f222c6` |
| 결과 `umk-u113.bin` 크기 | 1,048,576 바이트 |
| 결과 `umk-u113.bin` CRC32 | `46193a91` |
| 결과 `umk-u113.bin` SHA-256 | `7b883970d7a986a7f4c04c42e19f79e34fd81368423e4d0054271f5a9438927f` |
| 이지 페이탈리티 넣은 `mk3trlgy.u54` CRC32 | `f1c920d7` |
| 이지 페이탈리티 넣은 `mk3trlgy.u54` SHA-256 | `81b1df93665c769bbabb9e0f9a84c55927687566af3795dd58be481c9423075f` |
| 이지 페이탈리티 넣은 `mk3trlgy.u63` CRC32 | `dc056bbf` |
| 이지 페이탈리티 넣은 `mk3trlgy.u63` SHA-256 | `9503970a4bfb818afb730c8eb948555617829a3c207cd9a334c1607991a94e1e` |
| 첨부 `Mortal_Kombat_Trilogy_Arcade_rc3_KR_v1.1.html` | 1,052,650 바이트 · SHA-256 `87fced4d5bf3de3e34bc89152d0c05d68f4d48b150632bbf40de0e8237ba036b` |
| 첨부 `Mortal_Kombat_Trilogy_Arcade_rc3_KR_v1.1_IPS.zip` | 162,206 바이트 · SHA-256 `67bc29de618675fcd644442195751d2f6f92dc9d74c35f5fa6636905e1436482` |

</details>
<!-- HASH_TABLE_END -->

## 한글화한 것
- 오프닝 이야기
- 캐릭터 소개 (rc3 에 새로 생긴 카멜레온, 영어였던 캐멀레온 포함)
- 엔딩 글, 옮겨 온 메뉴·기술 문구

## 이지 페이탈리티 (선택)
FINISH HER 에서 가드를 누른 채 공격 버튼을 누르면 페이탈리티·프렌드십이 나갑니다.
rc2 패치에 들어 있던 기능을 옮긴 것이며, 끄면 게임 동작은 순정 rc3 와 같습니다.

## 그대로 둔 것
- 타이틀 로고, 메뉴 제목, rc3 에 새로 생긴 메뉴와 작은 글꼴 화면, 음성

## 검증 범위
- 확인됨 (창 없는 FBNeo 코어의 데모 화면): 오프닝 이야기, 캐릭터 소개
  (제이드·스콜피온·렙타일·캐멀레온·카멜레온·케이노·소냐·잭스), 카멜레온 초상화의 색 바꾸기
- 이지 페이탈리티 (창 없는 실행, 상대 체력을 낮춰서): 가드 조작으로 재부팅 없음, Noob Saibot 의 페이탈리티 두 가지와 프렌드십
- 미확인: 실제 패드, 다른 캐릭터의 이지 페이탈리티, 스테이지 페이탈리티·베이비, 엔딩 화면, 나머지 캐릭터 소개, 실기와 MiSTer

크레딧과 권리는 [RIGHTS.md](RIGHTS.md), 빌드 방법은 [docs/BUILD.md](docs/BUILD.md), 구조는 [docs/TECHNICAL.md](docs/TECHNICAL.md).
