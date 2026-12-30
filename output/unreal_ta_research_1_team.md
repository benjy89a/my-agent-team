# 이력서 갭 분석과 면접 대비

## 갭 표

| 요구 사항 | 판정 | 이력서 근거 | 갭 |
| --- | --- | --- | --- |
| 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 | 충족 | 영화·시리즈 VFX 회사에서 6년간 크리처와 디지털 더블의 리깅과 CFX를 담당했습니다. / ### 가상VFX스튜디오 A / 리깅 & CFX 아티스트 / 2022.03 ~ 현재 / - 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 / ### 가상VFX스튜디오 B / 주니어 리깅 아티스트 / 2020.01 ~ 2022.02 / - TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 | 영상(VFX) 분야의 캐릭터 리깅 실무는 확인되며, B 재직(2020.01~2022.02)과 A 재직(2022.03~현재)을 합치면 이력서 소개의 6년 주장과도 일치한다. 다만 게임 분야 리깅 경력은 자료 없음이며, A의 ‘현재’ 종료 시점은 이력서만으로 특정할 수 없다. |
| Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 | 충족 | PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축 / - 리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성 / Maya, Houdini, Python, PyMEL, OpenMaya, Vellum, nCloth, ShotGrid / - 사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행 | Maya 사용, Python, PyMEL, OpenMaya, 리깅 대상 자동화, 툴 개발 성과는 직접 확인된다. 다만 `maya.cmds` 사용은 이력서에 명시되지 않았고, 애니메이션 대상 툴 개발 사례도 없다. 개발 이후의 코드 저장소·버전 관리, 배포 방식, 오류 대응·개선 등 유지보수 책임은 문서화·교육 외에는 확인되지 않는다. VFX의 오프라인 렌더용 리그 제작 자동화 경험이므로, 게임 엔진의 실시간 런타임에서 동작하는 애니메이션 툴 경험을 의미하지는 않는다. |
| Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서에는 Animation Blueprint 사용, Anim Graph 구성, Control Rig를 Animation Blueprint에 연결한 절차적 리그/IK, 상태 전환 조건·디버깅, 성능 측정·조정이 확인되지 않는다. Control Rig와 State Machine도 개인 학습의 간단한 걷기·달리기 범위여서 실무 활용 경험으로 판단하기는 어렵다. |
| 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) / - 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 / - TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 | Unreal 사용은 개인 학습 프로젝트에서 확인되지만, 대상 에셋의 본 수, 버텍스당 스킨 인플루언스, LOD 단계 또는 조정 전후 수치는 없다. 프로파일링·검증 방법(SkeletalMeshReport, a.VisualizeLODs, stat GPUSkinCache, ProfileGPU) 사용도 확인되지 않는다. LOD 제작 경험은 없다. 또한 본 수/스킨 인플루언스 최적화 경험도 없으며, 스키닝 작업은 했지만 런타임 비용을 낮춘 기록은 없다. |
| 모션 캡처 데이터 정리와 리타기팅 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) / - 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 | 모션 캡처 원본 데이터의 노이즈·발 미끄러짐 등의 클린업, 소스/타깃 스켈레톤 매핑, 리타기팅 실행, 타깃 캐릭터에서의 결과 검수를 했다는 근거가 없다. |
| Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 | 전환 가능 | Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료 / Maya, Houdini, Python, PyMEL, OpenMaya, Vellum, nCloth, ShotGrid | Chaos Cloth를 포함한 실시간 엔진 도구 사용, 런타임 의상 또는 헤어 대상 설정, cloth painting·솔버 설정·성능/충돌 문제 해결을 했다는 근거가 없다. Unreal Engine 5 개인 프로젝트도 Control Rig와 State Machine 범위만 적혀 있어 실시간 의상·헤어 시뮬레이션 경험의 근거가 되지 않는다. |
| C++ 또는 Blueprint로 엔진 툴을 제작한 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서에는 C++ 사용, Blueprint 사용, Unreal 내 에디터 툴 구현, 툴 사용자, 배포·운영 근거가 없다. Control Rig와 State Machine은 실시간 엔진 애니메이션 자산 구성 경험이지만 오프라인 렌더링용 VFX 리그 제작·DCC 자동화와 달리, 게임 엔진 툴 제작 경험을 직접 증명하지는 않는다. |
| 아티스트 대상 툴 문서화와 교육 경험 | 충족 | 사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행 | 문서의 구체적 종류(퀵스타트, 레퍼런스, 트러블슈팅 등), 교육 방식(실습·데모·녹화 여부), 수료·참석 기록, 교육 후 사용자 피드백이나 툴 사용 개선 지표는 이력서에 없다. 또한 Unreal 기반 툴을 대상으로 한 문서화·교육 경험은 확인되지 않는다. |

## 전직 전략

### 한 줄 진단
- 지금도 지원은 가능하다. 다만 VFX 리깅·Maya 툴 개발 경력은 충분한 반면, 가장 큰 걸림돌은 **Unreal 기반 실시간 캐릭터 파이프라인을 성능 수치와 재현 가능한 결과물로 증명하지 못한 점**이다.

### 먼저 메울 갭 3개
1. **UE5 애니메이션 시스템과 실시간 최적화**
   - 공고의 Animation Blueprint·Control Rig·State Machine과 본 수·인플루언스·LOD 최적화 요구가 한 덩어리로 연결된다. 현재는 「Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)」까지라서, 실무 수준의 Anim Graph 연동·디버깅·성능 검증이 비어 있다.
   - 가장 먼저 하나의 UE5 프로젝트에서 Idle/Walk/Run/Jump, 발 접지 IK, LOD 0~3, 본·인플루언스 조정, `stat anim`·`ProfileGPU` 측정을 묶어 전후 비교 결과물로 만든다. VFX 리깅 역량을 게임 런타임 역량으로 번역하는 핵심 포트폴리오가 된다.

2. **Blueprint 기반 엔진 툴 제작**
   - Maya Python 툴 개발은 이미 강점이지만, 공고는 C++ 또는 Blueprint로 만든 엔진 툴을 요구한다. DCC 자동화 경험을 단순히 “엔진 경험”으로 주장하면 약하다.
   - Skeletal Mesh 또는 Animation Sequence를 검사·일괄 수정하는 Editor Utility Widget을 제작한다. 입력 검증, 오류 처리, 테스트 에셋 3개, 사용 절차, Git 변경 이력을 남겨야 기존 툴 개발 역량이 UE 워크플로에도 적용됨을 보여줄 수 있다.

3. **게임용 캐릭터 데이터 후처리: 모캡·Chaos Cloth**
   - 모캡 리타기팅과 Chaos Cloth는 각각 별도 요구지만, 게임 캐릭터를 실제로 엔진에서 운용하는 능력을 보여주는 보완 축이다. VFX의 애니메이션 품질 및 CFX 경험은 강하지만, 런타임 데이터 정리와 튜닝 기록이 없다.
   - 서로 다른 체형의 캐릭터 간 모캡 3개 클립을 리타기팅하고, 의상 1종에 Chaos Cloth를 적용한다. 발 미끄러짐·관절 꺾임·루트 이동, 관통·늘어짐·떨림을 체크리스트와 전후 영상으로 남긴다. 1번 프로젝트의 캐릭터를 그대로 쓰면 결과물이 분산되지 않는다.

### 이력서에서 앞세울 경험
- **캐릭터 리깅 실무**
  - 「영화·시리즈 VFX 회사에서 6년간 크리처와 디지털 더블의 리깅과 CFX를 담당했습니다.」
  - 게임 TA식 서술: 영화·시리즈 VFX 환경에서 크리처 및 디지털 더블 캐릭터의 바디·페이셜 리그와 변형 품질을 담당한 캐릭터 기술 아티스트.
  - 「장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작」
  - 게임 TA식 서술: 장편 프로젝트 3편에서 14종의 캐릭터 바디·페이셜 리그를 제작하며, 캐릭터별 요구에 맞는 컨트롤 구조와 변형 워크플로를 구축.

- **Maya Python 자동화 성과**
  - 「PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축」
  - 게임 TA식 서술: PyMEL·OpenMaya 기반 모듈형 오토 리깅 도구를 개발해 캐릭터당 리그 제작 리드타임을 10일에서 4일로 단축한 파이프라인 자동화 경험.
  - 「리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성」
  - 게임 TA식 서술: 반복 검수 항목을 Maya Python으로 자동화해 리그 품질 확인의 일관성과 작업 효율을 높인 경험.
  - `maya.cmds` 사용 여부, 배포 방식, Git 이력은 현재 이력서 근거가 없으므로 기재하지 않는다.

- **아티스트 지원과 확산 역량**
  - 「사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행」
  - 게임 TA식 서술: 애니메이터 사용자를 대상으로 리깅 툴 가이드를 문서화하고 분기별 교육을 운영하며, 툴 도입과 현업 활용을 지원한 경험.

- **CFX 전문성**
  - 「Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료」
  - 게임 TA식 서술: 의상·헤어 시뮬레이션 샷 120여 건을 수행하며 충돌, 움직임, 시각 품질을 조정한 CFX 경험.
  - Chaos Cloth 경험으로 표현하지 않고, UE 포트폴리오를 만든 뒤에는 실시간 의상 시뮬레이션 학습 결과를 별도 개인 프로젝트로 구분한다.

### 면접에서 말할 전직 이유의 뼈대
- 출발점: VFX 리깅과 CFX 현장에서 캐릭터의 변형 품질, 애니메이터 사용성, 반복 작업 자동화를 함께 다뤘다.
- 전환 동기: 캐릭터 리그를 제작 단계에서 끝내기보다, 엔진 안에서 애니메이션 상태·절차적 제어·성능 예산까지 고려해 플레이 경험에 직접 연결하는 일을 하고 싶다.
- 연결 근거: 모듈형 오토 리깅 툴로 제작 기간을 단축했고, 검수 자동화와 사용자 교육까지 맡았으므로 아티스트와 기술 사이의 반복 문제를 도구와 워크플로로 해결해 왔다.
- 현재 보완: UE5 개인 학습에서 Control Rig와 걷기·달리기 State Machine을 구성했으며, 이를 Animation Blueprint·최적화·엔진 툴·모캡·Chaos Cloth 결과물로 확장하고 있다.
- 마무리: VFX의 높은 캐릭터 품질 기준과 Python 기반 파이프라인 경험을 바탕으로, 게임 환경에서는 측정 가능한 런타임 비용과 아티스트 사용성을 함께 책임지는 캐릭터 TA가 되겠다.

## 사전 조사

**비슷한 공고: 게임 테크니컬 아티스트·캐릭터 리거 채용에서 반복적으로 요구하는 리깅, DCC 툴 개발, 엔진 연동 역량은 무엇인가?**

- 2개 자료(Indeed 채용 검색결과, Unreal 직무 글)에서 Python 또는 이에 준하는 스크립팅·프로그래밍 역량과 DCC 툴(Maya·3ds Max·Blender 등)을 다뤄야 한다는 내용이 제시된다. Unreal 글은 Maya·3ds Max·Python 등의 3D 소프트웨어에 스크립트를 작성해 툴 개발에 기여한다고 설명한다. (<https://kr.indeed.com/q-maya-채용공고.html?vjk=5bd2173fbb71d09e>, <https://www.unrealengine.com/tech-blog/jobs-in-unreal-engine---technical-artist?lang=ko>)
- 2개 자료에서 DCC와 게임 엔진을 함께 다루는 역량이 언급된다. Indeed 검색결과는 DCC 툴과 게임 엔진을 아우르는 문제 해결 능력 및 런타임 애니메이션 최적화 경험을, Unreal 글은 엔진/렌더링 프로그래머와의 협업, 프로파일링 기반 메모리·퍼포먼스 최적화를 제시한다. (<https://kr.indeed.com/q-maya-채용공고.html?vjk=5bd2173fbb71d09e>, <https://www.unrealengine.com/tech-blog/jobs-in-unreal-engine---technical-artist?lang=ko>)
- 블래스트의 애니메이션(Maya/Unreal) 담당자 1건은 Maya로 키 애니메이션 작업 가능을 자격요건으로, Unreal 및 모션 캡처 파이프라인 경험을 우대사항으로 적었다. 리깅 자체를 요구한다는 내용은 제공된 검색결과에서 확인되지 않는다. (<https://www.saramin.co.kr/zf_user/jobs/view?rec_idx=55092243>)
- 검색어: `게임 테크니컬 아티스트 Maya Python Unreal 채용`

**기술 기대 수준: Maya Python(cmds·PyMEL·OpenMaya)으로 리깅·애니메이션 툴을 개발할 때 실무 3년 이상 지원자에게 기대되는 설계, 배포, 유지보수 수준은 무엇인가?**

- 한 기술 아티클은 신규 Maya 툴의 안전한 기본값으로 모든 Maya에 포함된 `maya.cmds`를 제시하고, PyMEL은 현행 Maya에서 별도 pip 설치 여부를 확인해야 한다고 설명한다. 성능이 중요한 부분은 OpenMaya API 2.0(직접 메시 데이터 접근, 커스텀 커맨드·DG 노드)에 맞춘다고 구분한다. (<https://thetechnicalartist.com/maya/index.html>)
- 한 리깅 Python 아티클은 설계·유지보수 방향으로 입력 검증과 결과 리그 테스트, 함수 하나를 수정한 뒤 전체 캐릭터 리그를 재생성할 수 있는 구조, Git으로 추적·diff·리뷰 가능한 Python 리그 정의를 제시한다. 또한 리그 생성 성공만으로 충분하지 않고 애니메이터와 테스트해야 한다고 적었다. (<https://thetechnicalartist.com/maya/rigging-with-python.html>)
- Tech-Artists.org의 한 스튜디오 사례에서는 배포·인수인계 수준으로 publish 도구에서 Perforce의 자동 checkout/submit을 수행하고, 모델링·리깅·애니메이션 부서 간 명확한 산출물 기준과 검증 도구를 둔다고 밝혔다. Maya referencing으로 리그 업데이트를 애니메이터에게 전달한다고도 설명했다. 이는 업계 일반 요구가 아니라 해당 사례의 방식이다. (<https://www.tech-artists.org/t/best-practices-for-setting-up-a-scalable-rigging-pipeline-for-a-small-studio/18075>)
- 검색어: `Maya Python rigging tools OpenMaya pipeline best practices`

**기술 기대 수준: 언리얼 엔진 액션 RPG에서 Animation Blueprint, State Machine, Control Rig를 활용하는 테크니컬 아티스트에게 기대되는 구현·디버깅·최적화 범위는 무엇인가?**

- Epic Games의 Animation Optimization 문서는 Animation Blueprint의 성능이 매 Tick에서 Game Thread와 Worker Thread가 애니메이션을 처리하는 시간에 좌우된다고 설명한다. 블렌드, IK, 물리 시뮬레이션 등은 모두 성능 예산을 사용하며, 특히 Event Graph 로직은 비용이 큰 편이므로 줄이고 Thread Safe 함수로 옮겨 병렬 평가할 수 있다고 제시한다. (<https://dev.epicgames.com/documentation/unreal-engine/animation-optimization-in-unreal-engine>)
- Epic Games 문서상 Control Rig는 Animation Blueprint의 Anim Graph에서 Control Rig 노드로 연결해 사용할 수 있다. 동일 Skeletal Mesh용 Control Rig Asset과 Animation Blueprint Asset이 선행돼야 하며, 절차적 게임플레이 제어(지면 정렬·접점 등)를 구현하는 용도로 제시된다. (<https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>)
- Control Rig 노드 구현 시 입력 포즈·커브 전달, 초기 Transform을 Skeletal Mesh에서 가져오기, 입력 포즈 초기화, Global/Local Space에서의 포즈 평가를 설정할 수 있다. 문서는 Global Space 전달은 전역 포즈 일치를, Local Space는 로컬 Transform 일치를 보장한다고 설명한다. (<https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>)
- 검색어: `Unreal Engine Animation Blueprint Control Rig State Machine optimization`

**기술 기대 수준: 실시간 캐릭터의 본 수, 스킨 인플루언스, LOD 최적화는 언리얼 엔진에서 어떤 기준과 검증 절차로 수행되는가?**

- Epic 공식 문서는 Skeletal Mesh LOD 생성에 Skeletal Mesh Reduction Plugin(SkeletalMeshReduction)을 활성화하도록 안내한다. LOD 수를 지정하며, LOD 0은 최고 품질 원본이고 이후 LOD는 품질이 낮아진다. 재생성한 LOD는 외부 DCC에서 가져온 기존 LOD를 포함해 덮어쓴다. (<https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>)
- Epic 커뮤니티 튜토리얼 1건은 LOD가 캐릭터의 삼각형 수는 줄이지만 기본적으로 본 수를 줄이지 않는다고 설명한다. LOD별 비용 검증 도구로 SkeletalMeshReport, a.VisualizeLODs, stat GPUSkinCache, ProfileGPU를 제시하며, 본·인플루언스·모프 타깃·스킨 캐시 비용을 LOD별로 측정하는 절차를 다룬다. (<https://dev.epicgames.com/community/learning/tutorials/XvRDR/unreal-engine-skeletal-mesh-cost-in-unreal-lod-by-lod-bones-influences-morph-targets-and-the-skin-cache>, <https://forums.unrealengine.com/t/community-tutorial-skeletal-mesh-cost-in-unreal-lod-by-lod-bones-influences-morph-targets-and-the-skin-cache/2889995>)
- 검색어: `Unreal Engine skeletal mesh bones skin influences LOD optimization`

**기술 기대 수준: 모션 캡처 리타기팅과 Chaos Cloth 기반 의상·헤어 시뮬레이션을 게임 제작 파이프라인에 적용할 때 필요한 데이터 정리와 런타임 튜닝 역량은 무엇인가?**

- Epic의 Chaos Cloth 가이드는 실시간 히어로 에셋과 시네마틱 시퀀스용 고품질 클로스 시뮬레이션을 대상으로, 효율성과 시각적 충실도의 균형을 갖춘 프로덕션용 파이프라인을 다룬다. (<https://dev.epicgames.com/community/learning/tutorials/MZeq/unreal-engine-fortnite-chaos-cloth-demystified-a-zero-to-hero-guide-to-chaos-cloth>)
- Epic의 도구 개요에 따르면 Unreal Engine의 Chaos solver는 의상 파티클 시뮬레이션을 실행하는 저수준 솔버이며, Chaos Cloth 시뮬레이션은 cloth painting 워크플로로 커스터마이즈할 수 있다. (<https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>)
- 한 Unreal Engine 포럼 사례에서는 MetaHuman Creator용 리사이즈 Outfit Asset에 사용된 Dataflow 그래프가 sim mesh를 제거한다고 설명한다. 따라서 의상 리사이즈·변환 파이프라인에서는 시뮬레이션 메시 보존 여부를 확인해야 한다는 구체적 이슈가 제기된다. (<https://forums.unrealengine.com/t/intended-workflow-for-resizing-a-chaos-outfit-asset-while-preserving-cloth-simulation/2762838>)
- 검색어: `Unreal Engine motion capture retargeting Chaos Cloth workflow`

## 항목별 준비

### 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 (충족)

- **보완 행동:** 지원 전 1일 내 경력기술서에 A·B의 재직 월수와 프로젝트별 리깅 범위(바디·페이셜 리그, 스키닝, corrective blendshape)를 표로 정리하고, 영화 3편·캐릭터 14종·TV 시리즈 1건 이상을 포함한 4개 이상 항목으로 검증 가능하게 제출한다.
- **예상 질문:** VFX스튜디오 A에서 제작한 14종의 크리처·디지털 더블 바디·페이셜 리그 중 한 종을 골라, 본인 담당 범위와 애니메이터 사용을 고려한 설계를 설명해 주세요.
  - 답변 방향: ‘장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작’이라는 사실을 중심으로, 이력서에 기재된 범위 안에서 자신이 제작한 바디·페이셜 리그 업무를 설명한다.
- **예상 질문:** 게임 리깅 실무 경력은 이력서에서 확인되지 않는데, 오프라인 VFX용 리그 경험과 실시간 엔진용 리그의 제약 차이를 어떻게 검증하고 보완하겠습니까?
  - 답변 방향: 게임 실무 경력은 자료 없음을 분명히 하고, 개인 프로젝트의 ‘Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)’ 경험을 학습 출발점으로만 제시한다. VFX의 오프라인 렌더링 파이프라인 경험이 실시간 엔진 런타임 제약을 직접 증명하지는 않는다고 구분한다.

### Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 (충족)

- **보완 행동:** 2주 안에 `maya.cmds` 기반 리그 검수·배치 수정 도구 1개를 공개 저장소에 완성한다. 최소 10개 검수 규칙, 오류 항목 선택·자동 수정, 3개 테스트 캐릭터 실행 결과를 README와 데모 영상으로 남긴다. 이어 1주 안에 기존 오토 리깅 툴 또는 동등한 샘플 툴에 설치 절차·버전 태그·변경 로그·오류 보고 양식을 추가하고, 2회 이상 수정 이력을 커밋으로 확인 가능하게 한다.
- **사전 조사 반영:** 사전 조사의 Maya 툴 관행 중 `maya.cmds`가 기본 호환성 선택지이고 OpenMaya API가 성능 중요 구간에 쓰인다는 구분을 gap의 cmds 미명시 및 API 경험 확인 우선순위에 활용했다. 또한 입력 검증·리그 테스트·Git 추적·애니메이터 테스트가 유지보수 가능한 리깅 Python 툴의 보완 방향이라는 내용을 action의 검수 규칙, 테스트 캐릭터, 공개 저장소, 버전 태그·변경 로그·커밋 이력에 반영했다.
- **예상 질문:** PyMEL과 OpenMaya로 개발한 모듈형 오토 리깅 툴에서 각 API를 각각 어떤 기능에 사용했고, 10일에서 4일로 줄었다는 기간은 어떻게 측정했습니까?
  - 답변 방향: 장편 영화 3편의 크리처와 디지털 더블 캐릭터 14종 바디·페이셜 리그 제작 경험, 그리고 “PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축”한 사실을 중심으로 설명한다. 이력서에 없는 API별 구현 세부 사항이나 측정 방식은 사실처럼 덧붙이지 않는다.
- **예상 질문:** `maya.cmds`를 사용한 적이 있는지, 그리고 툴을 어떤 방식으로 배포·버전 관리·오류 수정했는지 설명해 주세요.
  - 답변 방향: 이력서에는 `maya.cmds`, 저장소, 배포 및 버전 관리가 명시되지 않았음을 분명히 하고, 확인 가능한 사실인 사내 리깅 툴 사용 문서 작성 및 애니메이터 20명 대상 분기별 교육 경험을 사용자 지원 사례로 한정해 설명한다. 지원 전 결과물로 보완한 경우에만 해당 결과물을 제시한다.
- **참고:** <https://thetechnicalartist.com/maya/index.html>, <https://thetechnicalartist.com/maya/rigging-with-python.html>

### Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 (전환 가능)

- **이어지는 경험:** 개인 프로젝트에서 Unreal Engine 5의 Control Rig와 걷기·달리기 State Machine을 직접 구성한 경험이 있다. VFX에서의 오프라인 렌더용 리그·CFX 경험은 캐릭터 변형과 컨트롤 설계의 기반이 되지만, 실시간 엔진에서는 매 프레임 평가 비용과 런타임 상태 전환을 고려해야 하므로, Animation Blueprint 운용 경험으로는 별도 검증이 필요하다.
- **보완 행동:** 4주 안에 UE5 샘플 이족 캐릭터 1종으로 Animation Blueprint 1개를 제작하고, Idle·Walk·Run·Jump 4개 상태와 전환 규칙을 Anim Graph에 구현한다. Control Rig 노드로 발 접지 IK 2개(좌·우)를 연동하고, Animation Blueprint Debugger로 상태 전환 8개 시나리오를 캡처한다. `stat anim` 또는 Unreal Insights로 IK 적용 전후 60초 플레이 구간을 각각 측정해 평균 Game Thread 애니메이션 시간을 기록한 포트폴리오 영상·그래프·프로젝트 문서를 남긴다.
- **사전 조사 반영:** 사전 조사의 Epic 문서를 gap과 action에 활용했다. Control Rig를 Animation Blueprint의 Anim Graph에서 Control Rig 노드로 연결할 수 있다는 내용을 근거로, 현재 이력서에 그 연동 근거가 없음을 갭으로 명시하고 Control Rig 노드 기반 발 접지 IK 산출물을 보완 행동으로 정했다. Animation Blueprint의 블렌드·IK·물리 및 Event Graph가 성능 예산을 사용한다는 내용을 근거로, 실시간 엔진에서의 측정·기록 행동을 포함했다.
- **예상 질문:** 개인 프로젝트에서 만든 Control Rig의 컨트롤 구성과 걷기·달리기 State Machine의 각 상태 및 전환 조건을 구체적으로 설명해 주세요.
  - 답변 방향: 이력서에 있는 “Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)” 범위에서, 실제 만든 컨트롤과 걷기·달리기 상태 구성까지만 설명한다. 이력서에 없는 전환 조건·디버깅·IK 구현 사실은 추가로 주장하지 않는다.
- **예상 질문:** Animation Blueprint의 Anim Graph에서 Control Rig 기반 IK를 연결하고, 실시간 성능 문제를 발견했을 때 어떤 방식으로 디버깅·최적화하겠습니까?
  - 답변 방향: 현재 이력서에는 Animation Blueprint 연결 및 성능 조정 경험이 없음을 분명히 하고, VFX의 오프라인 렌더 리그·CFX와 달리 게임에서는 런타임 매 프레임 평가 비용을 검증해야 한다는 학습 방향을 말한다. 완료한 개인 프로젝트 범위를 넘는 구현 경험으로 답하지 않는다.
- **참고:** <https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>, <https://dev.epicgames.com/documentation/unreal-engine/animation-optimization-in-unreal-engine>

### 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 (전환 가능)

- **이어지는 경험:** Unreal Engine 5에서 Skeletal Mesh 기반 Control Rig와 State Machine을 직접 구성한 개인 프로젝트가 있어, 게임 엔진 내 캐릭터 자산을 다루는 출발점은 있다. VFX에서의 바디·페이셜 리그 제작 및 스키닝 경험은 본 계층과 스킨 웨이트 품질을 이해하는 인접 경험이다. 다만 이력서의 VFX 작업은 오프라인 렌더용 제작 경험이며, 실시간 환경에서 프레임 예산을 기준으로 본 수·인플루언스·LOD 비용을 줄이고 검증한 경험과는 구분해야 한다.
- **보완 행동:** 4주 안에 UE5 이족 캐릭터 1종으로 최적화 전·후 비교 프로젝트를 완성한다. (1) 1주차에 Skeletal Mesh LOD 0~3을 제작·설정하고 각 LOD의 삼각형 수와 화면 크기 전환값을 표로 기록한다. (2) 2주차에 비변형·원거리용 본을 정리한 별도 최적화 메시/리그와 버텍스당 최대 인플루언스 4개 버전을 만들고, 원본과 본 수·최대 인플루언스 수를 수치로 비교한다. (3) 3주차에 SkeletalMeshReport, a.VisualizeLODs, stat GPUSkinCache, ProfileGPU로 LOD별 비용을 캡처한다. (4) 4주차에 동일 카메라 거리·동일 애니메이션에서 최소 3회 측정한 GPU 시간 또는 Skin Cache 관련 수치를 전·후 표와 영상으로 남긴다. 결과물에는 원본/최적화 FBX 또는 UE 프로젝트, LOD별 스크린샷, 측정 CSV를 포함한다.
- **사전 조사 반영:** 사전 조사의 Epic Skeletal Mesh LOD 문서를 활용해 LOD 0이 원본 최고 품질이고 이후 LOD가 낮은 품질이라는 실무 맥락을 gap과 4주 결과물의 LOD 0~3 설정에 반영했다. Epic 커뮤니티 튜토리얼을 활용해 LOD가 기본적으로 본 수를 줄이지 않는다는 점을 명시적으로 구분하고, 본·인플루언스 최적화와 LOD 제작 경험을 별개로 판정했다. 같은 자료에 제시된 SkeletalMeshReport, a.VisualizeLODs, stat GPUSkinCache, ProfileGPU를 action의 검증 산출물로 사용했다.
- **예상 질문:** 개인 Unreal Engine 5 프로젝트에서 사용한 이족 캐릭터의 Skeletal Mesh를 대상으로, 본 수·버텍스당 스킨 인플루언스·LOD를 각각 어떻게 확인하고 어떤 기준으로 조정했습니까?
  - 답변 방향: 이력서상 사실인 Control Rig와 걷기·달리기 State Machine 구성 범위까지만 설명한다. 본 수·인플루언스·LOD를 최적화하거나 측정한 사실은 이력서에 없으므로, 수행하지 않았다고 명확히 밝히고 현재 보완 프로젝트에서 검증할 계획을 제시한다.
- **예상 질문:** VFX 스키닝·리그 제작 경험을 오프라인 렌더용 품질 판단이 아니라 게임 런타임 성능 최적화로 전환할 때, 아직 검증되지 않은 역량은 무엇입니까?
  - 답변 방향: TV 시리즈 캐릭터 스키닝과 장편 영화의 바디·페이셜 리그 제작 경험을 바탕으로 웨이트와 변형 품질의 판단 경험을 설명한다. 동시에 UE에서 본 수·인플루언스·LOD별 비용을 프로파일링해 수치로 의사결정한 경험은 없다고 구분하고, 해당 측정 결과물을 만들겠다고 답한다.
- **참고:** <https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>, <https://dev.epicgames.com/community/learning/tutorials/XvRDR/unreal-engine-skeletal-mesh-cost-in-unreal-lod-by-lod-bones-influences-morph-targets-and-the-skin-cache>

### 모션 캡처 데이터 정리와 리타기팅 경험 (전환 가능)

- **이어지는 경험:** Unreal Engine 5의 Control Rig와 이족 보행 캐릭터 제어를 개인 프로젝트에서 다뤘고, VFX 실무에서 바디·페이셜 리그를 제작했다. 이는 소스·타깃 스켈레톤의 계층과 관절 동작을 이해하고 리타기팅 결과의 포즈 이상을 판단하는 기반으로 이어질 수 있다. 다만 이력서의 VFX 리깅은 오프라인 렌더용 제작 경험이며, 게임 런타임에서 모캡 데이터를 정리·매핑·재생하는 경험과는 구분된다.
- **보완 행동:** 2주 안에 서로 다른 비율의 이족 캐릭터 2종을 대상으로 모캡 클립 3개를 Unreal Engine 5에서 리타기팅하는 개인 프로젝트를 완료한다. 클립마다 클린업 전·후 영상, 스켈레톤 매핑 표, 발 미끄러짐·관절 꺾임·루트 이동을 포함한 10항목 검수표를 남기고, 3개 클립 모두에서 검수표의 수정 사항을 최소 1회 반영한 결과 영상을 포트폴리오에 게시한다.
- **예상 질문:** 이력서의 Unreal Engine 5 Control Rig 개인 프로젝트에서 이족 보행 캐릭터의 컨트롤과 걷기·달리기 State Machine을 각각 어떻게 구성했습니까?
  - 답변 방향: 개인 학습으로 2개월간 Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고, 간단한 걷기·달리기 State Machine을 구성한 사실을 중심으로 설명한다. 이력서에 없는 모캡 적용이나 리타기팅 수행 경험은 주장하지 않는다.
- **예상 질문:** 모캡 데이터 클린업, 스켈레톤 매핑, 리타기팅 결과 검수의 실무 경험이 없는데, 입사 후 이를 어떻게 검증하겠습니까?
  - 답변 방향: 모캡 실무 경험이 이력서에 없음을 인정하고, 바디·페이셜 리그 제작과 Unreal Control Rig 학습 경험을 바탕으로 관절 계층과 동작 이상을 점검하겠다고 답한다. 구체적 경험으로 제시할 수 있는 범위는 이력서의 리그 제작 및 개인 프로젝트까지로 한정한다.

### Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 (전환 가능)

- **이어지는 경험:** Houdini Vellum과 Maya nCloth로 의상·헤어 시뮬레이션 샷 120여 개를 완료한 직접적인 CFX 경험은 의상·헤어의 충돌, 움직임, 시각 품질을 조정하는 역량으로 이어질 수 있다. 그러나 이는 영화·시리즈 VFX의 오프라인 렌더 샷 작업이며, 게임 엔진에서 프레임 예산 안에 Chaos Cloth를 설정·튜닝·디버깅하는 런타임 경험과는 다르다.
- **보완 행동:** 3주 안에 Unreal Engine 5에서 의상 1종과 헤어 또는 보조 장식 1종에 Chaos Cloth를 적용한 데모를 만든다. 각 대상에 대해 페인트/충돌/솔버 관련 설정값을 기록하고, 걷기·달리기 동작에서 관통·과도한 늘어짐·떨림 3개 항목을 최소 2회 튜닝한 전·후 영상을 남긴다. 60초 이상의 플레이 영상 1개와 설정표 1개를 포트폴리오에 게시한다.
- **사전 조사 반영:** 판정과 갭에서 ‘실시간’ 요구를 단순 의상 시뮬레이션 경험이 아니라 Chaos Cloth의 런타임 파티클 시뮬레이션 및 cloth painting 기반 커스터마이즈 경험으로 구분했다. action에는 해당 자료를 바탕으로 의상·헤어 대상별 설정 기록과 튜닝 전·후 결과물을 남기도록 반영했다.
- **예상 질문:** Houdini Vellum과 Maya nCloth로 완료한 의상·헤어 시뮬레이션 샷 120여 개에서, 품질 문제를 어떤 기준으로 확인하고 조정했습니까?
  - 답변 방향: 이력서에 명시된 Vellum·nCloth 사용과 의상·헤어 시뮬레이션 샷 120여 개 완료 경험을 중심으로 답한다. 이력서에 없는 특정 문제 유형, 파라미터, 엔진 적용 사실은 덧붙이지 않는다.
- **예상 질문:** 오프라인 VFX CFX 경험은 있는데 Chaos Cloth 런타임 설정·성능 튜닝 경험은 없습니다. 두 환경의 차이를 어떻게 메우겠습니까?
  - 답변 방향: 영화·시리즈 VFX에서의 오프라인 렌더용 Vellum/nCloth 작업과 실시간 엔진의 런타임 제약이 다름을 명확히 인정한다. Unreal Engine 5를 Control Rig와 State Machine으로 학습한 사실 및 의상·헤어 시뮬레이션 실무 기반을 출발점으로, Chaos Cloth 결과물을 별도로 만들어 검증하겠다는 방향으로 답한다.
- **참고:** <https://dev.epicgames.com/community/learning/tutorials/MZeq/unreal-engine-fortnite-chaos-cloth-demystified-a-zero-to-hero-guide-to-chaos-cloth>, <https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>

### C++ 또는 Blueprint로 엔진 툴을 제작한 경험 (전환 가능)

- **이어지는 경험:** Unreal Engine 5 안에서 Control Rig와 State Machine을 구성한 개인 학습 경험은 엔진 에디터의 캐릭터·애니메이션 자산을 다뤄 본 인접 경험이다. 다만 이는 캐릭터 제어와 상태 머신 구성 사례이며, C++ 또는 Blueprint로 다른 사용자가 쓰는 엔진 툴을 제작한 사례는 아니다. VFX의 오프라인 리깅 툴·파이프라인 경험은 제작 과정 자동화 관점에서 전환 자산이 될 수 있으나, 실시간 엔진에서는 에디터 도구의 사용성, 에셋·워크플로 검증, 런타임 비용을 별도로 검증해야 한다.
- **보완 행동:** 6주 안에 Blueprint 기반 Editor Utility Widget 또는 Editor Utility Blueprint 1개를 제작해, Skeletal Mesh/Animation Sequence 검사·일괄 설정 등 반복 작업 1개를 자동화한다. Git 저장소에 Blueprint 그래프와 README를 남기고, 입력·출력·오류 처리·사용 절차를 포함한 문서 1개, 재현 가능한 테스트 에셋 3개, 수동 대비 처리 단계 또는 소요 시간 전후 비교 1건을 포트폴리오에 제시한다.
- **예상 질문:** Unreal Engine 5 개인 프로젝트에서 Control Rig와 걷기·달리기 State Machine을 각각 어떻게 구성했고, 어떤 문제를 직접 해결했습니까?
  - 답변 방향: 이력서에 기재된 “Control Rig로 이족 보행 캐릭터의 컨트롤”과 “간단한 걷기·달리기 State Machine 구성” 범위 안에서, 개인 학습 2개월 동안 직접 구성한 자산과 역할을 구분해 설명한다.
- **예상 질문:** C++ 또는 Blueprint로 다른 아티스트가 사용하는 Unreal 엔진 툴을 만든 사례와 배포·검증 근거를 보여줄 수 있습니까?
  - 답변 방향: 이력서에는 해당 사례가 없음을 명확히 인정한다. Unreal 개인 프로젝트는 Control Rig·State Machine 학습 경험이며, 엔진 툴 제작·배포 경험으로 과장하지 않는다.

### 아티스트 대상 툴 문서화와 교육 경험 (충족)

- **이어지는 경험:** 사내 리깅 툴의 사용 문서를 작성하고 실제 사용자 집단인 애니메이터 20명에게 분기별로 교육한 경험은 아티스트 대상 툴 문서화와 교육을 직접 수행한 근거다. VFX 파이프라인의 툴 문서·교육 경험은 게임 애니메이션 TA 역할의 아티스트 지원 업무로 이어질 수 있다. 다만 오프라인 렌더 중심 VFX 툴의 안내·교육과 실시간 엔진 워크플로의 안내·교육은 검증 항목과 성능 고려가 다를 수 있다.
- **보완 행동:** 2주 안에 기존 경험에서 공개 가능한 범위로 익명화한 툴 사용 가이드 샘플 2종(퀵스타트 1종, 오류 해결 FAQ 1종)과 30분 교육 세션 아젠다 1종을 포트폴리오에 만든다. 각 가이드에는 대상 사용자·사전 조건·단계·검증 결과를 명시하고, 최소 5개 체크 항목의 실습 확인표를 포함해 문서·교육 산출물 총 3개를 제시한다.
- **예상 질문:** 작성한 사내 리깅 툴 사용 문서는 어떤 사용자 과업을 다뤘고, 애니메이터 20명 대상 분기별 교육은 어떤 방식으로 운영했습니까?
  - 답변 방향: 이력서에 있는 사실인 사내 리깅 툴 사용 문서 작성, 애니메이터 20명 대상, 분기별 교육 진행을 중심으로 설명한다. 이력서에 없는 문서 형식이나 교육 운영 세부 사항은 단정하지 않는다.
- **예상 질문:** 교육 효과와 문서 품질을 어떤 지표나 피드백으로 검증했으며, Unreal처럼 실시간 제약이 있는 툴 교육에는 무엇을 추가하겠습니까?
  - 답변 방향: 이력서에는 교육 효과 측정이나 Unreal 툴 교육 근거가 없음을 밝힌다. 확인 가능한 기존 사실은 문서 작성과 분기별 교육 진행까지이므로, 측정 수치나 실시간 엔진 교육 경험을 이미 했다고 답하지 않는다.