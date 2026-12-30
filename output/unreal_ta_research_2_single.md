# 이력서 갭 분석과 면접 대비

## 갭 표

| 요구 사항 | 판정 | 이력서 근거 | 갭 |
| --- | --- | --- | --- |
| 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 | 충족 | 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 / - TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 | - |
| Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 | 충족 | PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축 / - 리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성 | maya.cmds 사용 경험은 이력서에 명시되어 있지 않고, 이력서상 도구 성과도 리깅 중심이다. |
| Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 개인 학습 2개월의 간단한 걷기·달리기 State Machine만 명시되어 있다. Animation Blueprint 활용, 전환 규칙의 확장, 게임플레이 조건에 따른 Control Rig 제어 경험은 이력서로 확인되지 않는다. |
| 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 | 부족 | - | 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험은 이력서에 없다. 영상 VFX의 오프라인 렌더용 리그·CFX는 런타임 프레임 예산, Skeletal Mesh LOD, GPU/CPU 성능을 검증하는 게임 최적화와 동일시할 수 없다. |
| 모션 캡처 데이터 정리와 리타기팅 경험 | 부족 | - | 모션 캡처 데이터 정리 또는 리타기팅 경험은 이력서에 없다. |
| Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 | 전환 가능 | Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료 | Chaos Cloth 사용, cloth painting, 실시간 성능 제약 아래의 의상·헤어 시뮬레이션, Unreal에서의 데이터 디버깅은 이력서에 없다. |
| C++ 또는 Blueprint로 엔진 툴을 제작한 경험 | 부족 | - | C++ 또는 Blueprint로 엔진 툴을 제작한 경험은 이력서에 없다. Maya Python 리깅 툴 개발은 인접한 자동화 경험이지만 엔진 툴 제작 경험으로는 확인되지 않는다. |
| 아티스트 대상 툴 문서화와 교육 경험 | 충족 | 사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행 | - |

## 전직 전략

### 전직 전략
- **한 줄 진단:** 지금도 지원은 가능하다. 영상 분야 리깅 6년, Maya Python 도구 개발, 문서화·교육은 강점이지만, 가장 큰 걸림돌은 게임 런타임의 본 수·스킨 인플루언스·LOD 최적화를 증명할 결과물이 없다는 점이다.

### 먼저 메울 갭 3개
- **1순위 — 실시간 최적화:** JD의 필수 요건이면서 현재 직접 근거가 전혀 없다. 캐릭터 1종으로 LOD 3단계, 본 수·최대 스킨 인플루언스·삼각형 수, 적용 전후 프레임 측정치를 남긴다. 오프라인 VFX의 고품질 리그 작업과 실시간 엔진의 성능 예산 검증은 별개임을 포트폴리오에서 분명히 한다.
- **2순위 — Animation Blueprint를 포함한 UE 애니메이션 시스템:** 「Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)」을 idle·walk·run·jump와 전환 규칙, Control Rig 보정이 있는 Animation Blueprint 데모로 확장한다.
- **3순위 — Chaos Cloth와 엔진 내 도구:** 「Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료」는 강한 인접 근거지만 런타임 Chaos 경험은 아니다. Chaos Cloth 데모 1개와 Blueprint 애니메이션 보조 도구 1개를 만들어 각각 영상과 설정 캡처로 검증 가능하게 한다.

### 이력서에서 앞세울 경험
- 「장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작」은 다양한 캐릭터 유형의 바디·페이셜 리그를 납품한 캐릭터 리깅 실무 경험으로 앞세운다.
- 「PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축」은 반복 리깅 공정을 모듈화하고 제작 리드타임을 60% 줄인 Maya 파이프라인 자동화 성과로 바꿔 쓴다.
- 「리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성」은 리그 품질 검증을 자동화한 TA형 도구 개발 경험으로 쓴다.
- 「사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행」은 아티스트 온보딩, 툴 문서화, 사용자 교육을 운영한 경험으로 쓴다.
- CFX는 오프라인 시뮬레이션 전문성으로 정확히 위치시킨다. 실시간 Chaos Cloth 경험이라고 쓰지 말고, 런타임 데모 결과물이 생긴 뒤에만 실시간 전환 학습 결과를 별도 항목으로 제시한다.

### 면접에서 말할 전직 이유의 뼈대
- 영화·시리즈 VFX에서 캐릭터 리그, 스키닝, 보조 변형, CFX를 담당하며 애니메이터가 사용할 제작 기반을 만들어 왔다고 설명한다.
- 반복 작업을 자동화해 리그 제작 기간을 10일에서 4일로 줄였고, 문서와 교육으로 사용자 채택까지 맡았다는 점을 게임 애니메이션 TA 역할과 연결한다.
- 게임으로의 전환은 영상 경험을 실시간 경험으로 과장하는 것이 아니라, Unreal Engine 5 개인 프로젝트에서 Control Rig와 State Machine을 직접 시작한 뒤 런타임 최적화·Animation Blueprint·Chaos Cloth를 결과물로 보완하는 과정이라고 말한다.
- 오프라인 렌더는 샷 품질과 복잡한 변형·시뮬레이션에 강점이 있는 반면, 실시간 엔진은 프레임 예산 안에서 본 수·스킨 인플루언스·LOD와 런타임 동작을 검증해야 한다는 차이를 인식하고 있음을 분명히 한다.

## 사전 조사

**비슷한 공고: 언리얼 엔진 기반 게임 테크니컬 아티스트·캐릭터 리거 공고에서 반복적으로 요구하는 역량은 무엇인가?**

- Magic Media의 동일 공고가 3개 검색 결과에 반복되어, Maya에서 사실적·세미 사실적 캐릭터용으로 애니메이터 친화적이고 견고한 리그를 만들고, 높은 품질의 디포메이션 및 Unreal Engine 연동을 보장하는 역량을 요구한다. (<https://jobs.workable.com/view/mooofacUhDM39u3cYqdvLW/remote-technical-animator-/-rigger-(maya,-unreal)-in-lisbon-at-magic-media>, <https://www.studiomate.com/jobs/theirstack_933559427>, <https://sigma.world/projects/igaming-careers/product-design/technical-animator-rigger-maya-unreal/>)
- 검색어: `Unreal technical animator job Maya rigging requirements`

**기술 기대 수준: Maya Python(cmds·PyMEL·OpenMaya)으로 리깅·애니메이션 파이프라인 툴을 개발할 때 실무 3년 이상 지원자에게 기대되는 구현 범위는 어디까지인가?**

- Autodesk 문서상 maya.cmds는 MEL 명령의 Python 래퍼이며, PyMEL은 cmds 위에서 클래스 계층 구조로 명령을 구성한다. maya.OpenMaya(Python API 1.0)와 maya.api.OpenMaya(Python API 2.0)는 Maya 플러그인·애플리케이션 개발에 사용된다. 따라서 검색 결과는 세 라이브러리의 역할과 적용 범위는 설명하지만, ‘실무 3년 이상’ 지원자에게 요구되는 리깅·애니메이션 파이프라인 구현 범위나 연차별 기준은 제시하지 않는다. (<https://help.autodesk.com/cloudhelp/2022/ENU/Maya-Scripting/files/GUID-49701DA7-9224-424D-93F7-EC1DA779C99C.htm>, <https://help.autodesk.com/cloudhelp/2023/ENU/Maya-Tech-Docs/PyMel/index.html>)
- Indeed 검색결과의 한 채용공고에서는 업계 경력 3년 이상 또는 이에 준하는 실무 경험자를 대상으로, 3ds Max·Maya를 활용한 리깅 및 애니메이션 제작과 Unreal Engine 5에서 자연스러운 모션을 활용할 수 있는 역량을 요구한다. 다만 Python 기반 파이프라인 툴 구현 범위는 이 결과에 명시되지 않았다. (<https://kr.indeed.com/q-maya-구인-채용공고.html?vjk=6d9f99c0b03ce99d>)
- 별도의 Maya rigger 공고 1건은 Maya로 헤어 다이내믹과 페이셜 리깅을 제작하는 업무에 Python 스킬을 요구하고, 메카닉·로봇 리깅 및 헤어 다이내믹 경험을 우대한다. 경력 3년 이상 기준은 이 공고 내용에 보이지 않는다. (<https://zighang.com/recruitment/aa00caf5-12b2-4da3-9100-b418a53a5845>)
- Scanline VFX의 Maya Lead Software Engineer 공고 1건은 Maya 중심 VFX 워크플로를 지원하는 툴의 작성·유지보수, 비기술 이해관계자와의 요구사항 정의·문서화, 그리고 요구사항을 팀 구현용 기술 구성요소로 해석하는 업무를 제시한다. 이는 Lead 직무 내용이며 3년 이상 지원자 기준으로 제시된 것은 아니다. (<https://kr.linkedin.com/jobs/view/lead-software-engineer-maya-at-scanline-vfx-4316049688>)
- 검색어: `Maya Python rigging pipeline tools cmds PyMEL OpenMaya` / `Maya Python 리깅 애니메이션 파이프라인 툴 개발 경력 3년 이상 채용 공고`

**기술 기대 수준: Unreal Engine의 Animation Blueprint, Control Rig, State Machine은 액션 RPG 캐릭터 애니메이션 제작에서 어느 수준까지 활용할 수 있어야 하는가?**

- Epic 공식 문서는 Animation Blueprint 안에서 State Machine을 만들고, 캐릭터의 idle·walk·run·jump 같은 이동 상태별 애니메이션과 상태 전환을 구성할 수 있어야 한다고 설명한다. 복잡한 블렌딩을 과도하게 복잡한 Anim Graph 없이 구성하는 용도다. (<https://dev.epicgames.com/documentation/unreal-engine/state-machines-in-unreal-engine>)
- 같은 문서에서 State Machine은 Anim Graph에서 생성해 Output Pose에 연결하며, 기본 상태(일반적인 locomotion에서는 idle)를 설정하고 각 상태 및 전환을 만드는 흐름을 제시한다. 이를 위해 Animation Blueprint 사용법과 인터페이스 이해가 전제된다. (<https://dev.epicgames.com/documentation/unreal-engine/state-machines-in-unreal-engine>)
- Epic 공식 문서는 Control Rig를 Animation Blueprint의 Control Rig 노드로 참조해, 지면 정렬이나 임의 접점 같은 Control Rig 기능을 게임플레이에 따라 절차적으로 제어할 수 있다고 설명한다. 이를 위해 동일 Skeletal Mesh용 Control Rig Asset과 Animation Blueprint Asset이 필요하며, 입력 포즈·커브 전달 및 로컬/글로벌 공간 포즈 전달 설정도 제공된다. (<https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>)
- 검색어: `Unreal Engine Animation Blueprint Control Rig State Machine production`

**기술 기대 수준: 실시간 캐릭터에서 본 수, 스킨 인플루언스, LOD 최적화는 어떤 성능 기준과 검증 절차로 수행하는가?**

- Unreal Engine 공식 문서는 Skeletal Mesh Reduction Plugin을 활성화한 뒤 Skeletal Mesh Editor의 LOD Settings에서 LOD 수를 지정하고 Apply Changes로 생성하는 절차를 제시한다. 생성 후 LOD는 Viewport의 LOD 메뉴에서 확인할 수 있으며, LOD 0은 최고 품질이고 번호가 증가할수록 품질이 낮아진다. 이 자료에는 본 수·스킨 인플루언스·프레임 등 구체적인 성능 기준은 제시되지 않는다. (<https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>)
- Epic 포럼의 한 사용자 경험담은 RTS 캐릭터 최적화 방법으로 본 수를 30개 미만(예: 손가락 비활성화), 버텍스 수를 1,000개 미만, 머티리얼 수를 1개로 낮추고 LOD 캐릭터의 머티리얼 복잡도를 낮추는 방법을 언급한다. 같은 스레드에는 Simplygon으로 LOD의 정점·면을 줄였는데 성능이 오히려 저하됐다는 사례도 있어, LOD 적용 결과는 실제 성능 측정으로 검증할 필요가 있음을 시사한다. 이는 포럼 내 개별 사용자 의견 및 사례다. (<https://forums.unrealengine.com/t/optimization-skeletalmesh/52203>)
- 검색어: `Unreal Engine skeletal mesh bone influence LOD optimization`

**기술 기대 수준: 모션 캡처 리타기팅 및 Chaos Cloth 기반 의상·헤어 시뮬레이션 업무에서 요구되는 데이터 정리와 디버깅 역량은 무엇인가?**

- Epic의 Chaos Cloth 도구 개요는 Chaos solver가 의복 파티클 시뮬레이션을 담당하며, 시뮬레이션을 맞춤 설정하기 위한 cloth painting 워크플로를 다룬다고 설명한다. 따라서 의상·헤어 시뮬레이션 업무 준비에는 파티클 기반 의복 시뮬레이션과 cloth painting 데이터 조정 이해가 관련된다. (<https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>)
- Epic 포럼의 한 사례에서는 리사이즈 과정에서 Dataflow 그래프가 sim mesh를 제거하고, 리사이즈 적용 뒤 simulation-to-render deformation이 시뮬레이션 영역에서 손상될 수 있다고 설명한다. 이 사례 기준으로 sim mesh, render mesh, weight map, constraint, proxy-deformer 데이터를 보존·점검하고 변형 오류를 디버깅하는 역량이 필요하다. (<https://forums.unrealengine.com/t/intended-workflow-for-resizing-a-chaos-outfit-asset-while-preserving-cloth-simulation/2762838>)
- 검색어: `Unreal Engine mocap retargeting Chaos Cloth workflow` / `Unreal Engine mocap retargeting Chaos Cloth workflow`

## 항목별 준비

### 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 (충족)

- **보완 행동:** 지원 전 1주 안에 14종 리그 중 바디·페이셜·스키닝·보조 변형 사례를 각각 1개 이상 골라, 역할·문제·해결·애니메이터 전달 결과를 담은 4페이지 포트폴리오 PDF 1개를 완성한다.
- **예상 질문:** 6년간의 리깅 경력 중 애니메이터가 실제로 사용한 바디·페이셜 리그의 설계와 검수 과정을 설명해 주세요.
  - 답변 방향: 「장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작」과 「TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업」을 바탕으로, 맡은 리그 범위와 변형 작업을 사실대로 설명한다.
- **예상 질문:** 영상 리그 경력이 게임 런타임 캐릭터 리그 요구와 다를 수 있는데, 어떤 실시간 제약을 직접 다뤘습니까?
  - 답변 방향: 이력서에는 실시간 제약을 직접 다룬 경력이 없음을 분명히 하고, Unreal 개인 프로젝트로 전환 준비를 시작했다는 사실까지만 설명한다.

### Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 (충족)

- **보완 행동:** 지원 전 2주 안에 maya.cmds로 조인트·컨트롤러 생성, 네이밍 검증, 스킨 영향 수 검사 기능을 가진 Maya 툴 1개를 만들고, 기존 PyMEL·OpenMaya 도구와 함께 README·사용 GIF·테스트 캐릭터 1종을 공개 가능한 포트폴리오 형태로 정리한다.
- **사전 조사 반영:** Autodesk 자료를 gap과 action에 사용했다. maya.cmds, PyMEL, OpenMaya가 서로 다른 Maya Python 개발 인터페이스라는 점을 기준으로, 이력서에 명시되지 않은 maya.cmds 구현물을 별도로 남기도록 했다.
- **예상 질문:** 모듈형 오토 리깅 툴에서 PyMEL과 OpenMaya를 각각 어떤 문제에 사용했고, 10일에서 4일로 단축한 측정 기준은 무엇이었습니까?
  - 답변 방향: 「PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축」을 중심으로, 이력서에 적힌 기간 단축 결과와 사용 기술을 설명한다.
- **예상 질문:** maya.cmds 기반 구현이나 애니메이션 파이프라인용 툴 유지보수 경험을 보여 줄 수 있습니까?
  - 답변 방향: 이력서에 maya.cmds 및 애니메이션 파이프라인 유지보수 경험은 명시되지 않았다고 답하고, 「리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성」 경험을 검수 자동화 사례로 한정해 설명한다.
- **참고:** <https://help.autodesk.com/cloudhelp/2022/ENU/Maya-Scripting/files/GUID-49701DA7-9224-424D-93F7-EC1DA779C99C.htm>, <https://help.autodesk.com/cloudhelp/2023/ENU/Maya-Tech-Docs/PyMel/index.html>

### Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 (전환 가능)

- **이어지는 경험:** Control Rig와 걷기·달리기 State Machine을 Unreal Engine 5에서 직접 구성한 개인 프로젝트가 있어, Animation Blueprint를 포함한 게임 애니메이션 시스템 활용으로 확장할 출발점이 있다.
- **보완 행동:** 지원 전 3주 안에 기존 이족 보행 프로젝트에 Animation Blueprint 1개를 추가하고 idle·walk·run·jump 4개 상태와 전환 규칙을 구성한다. Control Rig 노드로 지면 정렬 또는 접점 보정 1개를 연결한 뒤, 60초 플레이 영상과 Anim Graph·State Machine 캡처 3장을 포트폴리오에 남긴다.
- **사전 조사 반영:** Epic 문서를 gap과 action에 사용했다. State Machine이 Animation Blueprint의 Anim Graph에서 상태·전환을 구성하는 방식, 그리고 Animation Blueprint의 Control Rig 노드로 게임플레이에 따른 절차적 제어를 할 수 있다는 범위를 기준으로 보완 결과물을 정했다.
- **예상 질문:** 개인 프로젝트에서 Control Rig 컨트롤과 걷기·달리기 State Machine을 어떻게 구성했습니까?
  - 답변 방향: 「Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)」에 적힌 범위 안에서 Control Rig와 두 이동 상태를 만들었다고 설명한다.
- **예상 질문:** Animation Blueprint 안에서 상태 전환, 입력 포즈, Control Rig 연동을 구현한 사례가 있습니까?
  - 답변 방향: 이력서에는 Animation Blueprint 및 해당 연동 사례가 없다고 명확히 답한다. Control Rig와 State Machine 개인 학습 경험까지만 제시한다.
- **참고:** <https://dev.epicgames.com/documentation/unreal-engine/state-machines-in-unreal-engine>, <https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>

### 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 (부족)

- **보완 행동:** 지원 전 3주 안에 Unreal Engine 5에서 동일 캐릭터 1종의 LOD 3단계를 만들고, 각 단계의 본 수·최대 스킨 인플루언스·삼각형 수를 기록한다. LOD 적용 전후 동일 카메라·동일 장면의 프레임 측정값을 표 1개와 60초 비교 영상 1개로 남기고, Viewport에서 각 LOD를 확인한 캡처 3장을 첨부한다.
- **사전 조사 반영:** Epic 문서를 gap과 action에 사용했다. Skeletal Mesh Editor의 LOD Settings로 LOD를 만들고 Viewport에서 확인하는 절차를 기준으로, LOD 단계별 수치 기록과 적용 전후 측정 결과물을 요구했다. 문서에 구체적 성능 기준은 없으므로 임의의 합격 기준은 제시하지 않았다.
- **예상 질문:** 실시간 환경에서 본 수, 스킨 인플루언스, LOD를 조정하고 성능을 측정한 사례를 설명해 주세요.
  - 답변 방향: 이력서에 해당 경험이 없다고 답한다. 영상 VFX에서 수행한 리그·CFX 업무를 실시간 최적화 경험으로 주장하지 않는다.
- **예상 질문:** 오프라인 렌더용 VFX 리그를 게임용 Skeletal Mesh로 옮길 때 어떤 제약과 검증이 필요하다고 보나요?
  - 답변 방향: 이력서의 직접 경험으로 답할 근거는 없다고 밝힌다. 지원 전 Unreal 학습 결과물이 준비되어 있다면 그 결과물의 측정 범위만 설명하고, 없다면 추측으로 채우지 않는다.
- **참고:** <https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>

### 모션 캡처 데이터 정리와 리타기팅 경험 (부족)

- **보완 행동:** 지원 전 2주 안에 공개 모션 데이터 3개 클립을 동일 이족 캐릭터에 리타기팅하고, 클립별 원본·정리 후·리타기팅 후를 비교하는 45초 영상 1개와 루트·발 접지·스켈레톤 매핑 점검표 1개를 만든다.
- **예상 질문:** 모션 캡처 데이터를 정리하고 다른 스켈레톤으로 리타기팅한 실무 사례가 있습니까?
  - 답변 방향: 이력서에 모션 캡처와 리타기팅 경험이 없다고 답한다.
- **예상 질문:** 리타기팅 뒤 발 미끄러짐이나 루트 모션 문제를 어떻게 진단했습니까?
  - 답변 방향: 이력서에 해당 디버깅 경험이 없다고 답하며, 경험하지 않은 해결 절차를 실무 경험처럼 말하지 않는다.

### Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 (전환 가능)

- **이어지는 경험:** Vellum과 nCloth로 의상·헤어 시뮬레이션 샷을 완료한 경험은 파티클 기반 시뮬레이션 결과를 조정하고 샷 단위로 완성한 인접 경험이다. 다만 이는 오프라인 VFX 시뮬레이션이며 Unreal의 Chaos Cloth 런타임 설정·디버깅 경험과는 구분해야 한다.
- **보완 행동:** 지원 전 3주 안에 Unreal Engine 5에서 의상 1벌을 Chaos Cloth로 설정하고 cloth painting 데이터 2종을 조정한다. 걷기·달리기 상태에서 2가지 설정을 비교한 60초 영상 1개, cloth paint·충돌·시뮬레이션 설정 캡처 4장, 알려진 문제와 수정 결과 3건을 포트폴리오에 남긴다.
- **사전 조사 반영:** Epic Chaos Cloth 자료를 gap과 action에 사용했다. Chaos solver와 cloth painting이 Unreal 실시간 의상 시뮬레이션의 별도 학습 범위임을 반영해, 오프라인 Vellum·nCloth 경험을 전환 가능으로만 판정하고 Chaos Cloth 결과물을 요구했다.
- **예상 질문:** Vellum과 nCloth로 완료한 120여 개 샷에서 의상 또는 헤어 시뮬레이션의 품질 문제를 어떻게 해결했습니까?
  - 답변 방향: 「Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료」를 근거로, 사용 툴과 완료한 샷 규모를 설명한다. 이력서에 없는 구체적 문제 해결 사례는 만들지 않는다.
- **예상 질문:** Chaos Cloth에서 cloth painting, 충돌, sim mesh와 render mesh 문제를 디버깅한 경험이 있습니까?
  - 답변 방향: 이력서에 Chaos Cloth 및 Unreal 런타임 디버깅 경험이 없다고 답한다. Vellum·nCloth 경험을 Chaos Cloth 실무 경험으로 바꿔 말하지 않는다.
- **참고:** <https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>

### C++ 또는 Blueprint로 엔진 툴을 제작한 경험 (부족)

- **보완 행동:** 지원 전 2주 안에 Blueprint로 애니메이션 디버그 UI 또는 캐릭터 애니메이션 파라미터 전환 도구 1개를 제작하고, 입력·출력·사용 절차를 보여 주는 30초 영상 1개와 노드 그래프 캡처 2장을 남긴다.
- **예상 질문:** C++ 또는 Blueprint로 제작해 팀이 사용한 엔진 툴이 있습니까?
  - 답변 방향: 이력서에 C++ 또는 Blueprint 엔진 툴 경험은 없다고 답한다. 「리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성」은 Maya 내 자동화 사례로만 설명한다.
- **예상 질문:** Maya Python 툴과 Unreal 엔진 툴은 배포·유지보수 측면에서 무엇이 다르다고 생각합니까?
  - 답변 방향: 이력서에는 엔진 툴 배포·유지보수 경험이 없다고 밝힌다. 확인되지 않은 비교 경험을 주장하지 않는다.

### 아티스트 대상 툴 문서화와 교육 경험 (충족)

- **보완 행동:** 지원 전 1주 안에 기존 문서화·교육 경험을 익명화한 2페이지 툴 온보딩 샘플 1개로 재구성한다. 설치·실행·오류 대응·피드백 경로를 포함하고, 교육 대상 20명과 분기별 진행 사실을 경력 기술서의 정량 성과로 명시한다.
- **예상 질문:** 애니메이터 20명 대상 교육에서 어떤 리깅 툴 문서를 만들었고, 교육을 어떻게 운영했습니까?
  - 답변 방향: 「사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행」을 근거로 문서 작성과 분기별 교육 운영 사실을 설명한다.
- **예상 질문:** 교육 후 사용자 오류나 툴 사용성 피드백을 수집해 문서를 개정한 사례가 있습니까?
  - 답변 방향: 이력서에는 피드백 수집·문서 개정 사례가 명시되지 않았음을 밝히고, 문서 작성 및 교육 진행 경험까지만 답한다.