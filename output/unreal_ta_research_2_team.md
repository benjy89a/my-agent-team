# 이력서 갭 분석과 면접 대비

## 갭 표

| 요구 사항 | 판정 | 이력서 근거 | 갭 |
| --- | --- | --- | --- |
| 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 | 충족 | 영화·시리즈 VFX 회사에서 6년간 크리처와 디지털 더블의 리깅과 CFX를 담당했습니다. / - 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 / - TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 | 게임 분야 리깅 실무는 자료 없음이다. 다만 요구 사항은 게임 또는 영상 분야이므로, 영상 분야 캐릭터 리깅 3년 이상 요건 자체는 충족한다. |
| Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 | 전환 가능 | PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축 / - 리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성 / Maya, Houdini, Python, PyMEL, OpenMaya, Vellum, nCloth, ShotGrid | cmds 사용 여부는 자료 없음이다. PyMEL과 OpenMaya의 사용은 확인되지만, cmds·PyMEL·OpenMaya 각각을 어떤 기능에 사용했는지, 애니메이션 툴 개발 사례, 배포 후 유지보수·버전 관리·사용자 이슈 대응 경험은 자료 없음이다. |
| Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | Control Rig는 컨트롤 제작 사실만 확인되며, Animation Blueprint의 Control Rig 노드로 연동하거나 게임플레이에 따라 절차적으로 제어·디버깅한 사례는 없다. State Machine도 걷기·달리기 구성만 확인되며, 상태·전환 규칙, Anim Graph와 Output Pose 연결, 실행 중 블렌딩·전환 검증은 확인되지 않는다. Animation Blueprint는 생성·구성·변수 연동·디버깅을 했다는 이력서 근거가 없다. |
| 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 | 전환 가능 | TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 / - Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서에는 실시간 렌더링 환경에서의 캐릭터 최적화 사례가 없다. 본 개수 조정, 스킨 인플루언스 수 제한·정리, Skeletal Mesh LOD 생성 또는 설정의 직접 근거가 각각 없다. 최적화 대상, 조정 방식, 품질·성능 검증 절차, 결과 수치도 없다. VFX의 오프라인 렌더링용 리그·스키닝 작업과 게임 엔진의 런타임 Skeletal Mesh 최적화는 검증 환경과 성능 제약이 다르다. |
| 모션 캡처 데이터 정리와 리타기팅 경험 | 부족 | - | 이력서에 모션 캡처 원본 데이터 정리, 스켈레톤·리그 매핑, 리타기팅, 결과 검수 경험이 명시되어 있지 않다. Unreal Engine 5 개인 프로젝트는 Control Rig와 State Machine 구성 경험이지만 모션 캡처 리타기팅 수행 근거는 아니다. |
| Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 | 전환 가능 | Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료 / Maya, Houdini, Python, PyMEL, OpenMaya, Vellum, nCloth, ShotGrid | Chaos Cloth 사용, Unreal Engine 내 cloth painting 세팅, 실시간 환경에서의 변형 문제 조정 또는 디버깅 경험은 이력서에 없다. 오프라인 Vellum·nCloth 샷 완료 경력만으로 실시간 의상·헤어 시뮬레이션 경험을 충족했다고 보기 어렵다. |
| C++ 또는 Blueprint로 엔진 툴을 제작한 경험 | 부족 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서에는 C++ 사용, Blueprint 사용, Unreal Editor용 툴 기능, 에디터 내 배포, 다른 사용자의 사용, 유지보수에 관한 직접 근거가 없다. Control Rig와 걷기·달리기 State Machine 구성은 캐릭터 애니메이션 구현/학습 사례이지 엔진 툴 제작 사례로 볼 수 없다. |
| 아티스트 대상 툴 문서화와 교육 경험 | 충족 | 사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행 | 이력서상 문서의 형식(매뉴얼·위키·릴리스 노트 등), 교육의 커리큘럼·온보딩 여부, 교육 후 사용자 성과나 만족도는 확인되지 않는다. 다만 아티스트 사용자(애니메이터)를 대상으로 한 툴 문서화와 정기 교육을 직접 수행한 사실은 확인된다. |

## 전직 전략

### 한 줄 진단
- **지원은 가능하나, 즉시 보완이 필요한 전환 지원**이다. 영상 VFX 캐릭터 리깅·Maya 자동화·아티스트 교육 역량은 강하지만, 가장 큰 걸림돌은 **Unreal에서 검증된 엔진 툴 제작과 실시간 캐릭터 파이프라인 경험(최적화·리타기팅)**의 부재다.

### 먼저 메울 갭 3개
1. **Unreal 엔진 툴 제작 경험**
   - C++ 또는 Blueprint 기반 엔진 툴은 현재 직접 증거가 없다. Maya 툴 개발 역량이 있어도, 채용 측에서는 Unreal 에디터 안에서 자산을 검사·수정·배포하는 역량을 별도로 볼 가능성이 높다.
   - Editor Utility Widget 또는 C++ Editor 모듈로 애니메이션 자산 검수·일괄 수정 툴 1개를 만든다. Skeleton 호환성 검사, 메타데이터 일괄 수정, CSV 결과 출력처럼 최소 3개 기능을 구현하고 30개 이상 자산에서 처리 시간과 오류 검출 결과를 기록한다.
   - 이 결과물은 Maya Python 자동화 경험을 게임 엔진 툴 제작 역량으로 연결하는 가장 직접적인 증거가 된다.

2. **실시간 캐릭터 최적화와 Animation Blueprint 연동**
   - 현재 UE5 경험은 Control Rig와 걷기·달리기 State Machine의 개인 학습에 머문다. 본 수·스킨 인플루언스·LOD 최적화, Animation Blueprint 안에서의 상태 전환과 Control Rig 연동은 아직 제시할 수 없다.
   - 동일 캐릭터에 Idle·Walk·Run 상태, 전환 규칙, Control Rig 노드를 포함한 Animation Blueprint를 구성한다. 이어서 LOD 3단계 이상과 스킨 인플루언스·본 수 조정 전후를 비교하고, 동일 조건에서 실제 측정한 결과를 남긴다.
   - 리그 품질뿐 아니라 런타임 제약과 검증 절차를 이해한다는 포트폴리오가 필요하다.

3. **모션 캡처 정리·리타기팅**
   - 이 항목은 이력서에 인접 경험조차 거의 없으며, 요구 사항 중 가장 명확한 공백이다. 다만 위 두 과제보다 먼저 단독 학습하기보다, Animation Blueprint 프로젝트와 한 캐릭터·한 UE5 프로젝트 안에서 묶어 완성하는 편이 효율적이다.
   - 서로 다른 스켈레톤 2종에 모션 캡처 클립 10개를 리타기팅하고, 소스·타깃 매핑표, 전후 영상, 발 미끄러짐·관절 회전·루프 전환 검수 기록을 남긴다.
   - Chaos Cloth는 Vellum·nCloth 실무 경험이 강한 전환 근거이므로, 위 3개를 마친 뒤 의상·헤어 1종 데모로 보완한다.

### 이력서에서 앞세울 경험
- 「영화·시리즈 VFX 회사에서 6년간 크리처와 디지털 더블의 리깅과 CFX를 담당했습니다.」
  - 영상 VFX 환경에서 크리처와 디지털 더블의 바디·페이셜 리그, 스키닝, 보조 변형을 제작한 캐릭터 테크니컬 아티스트로 정리한다.
  - 게임 실시간 경력처럼 표현하지 말고, 고품질 변형·애니메이터 사용성·캐릭터별 리그 설계 경험을 핵심으로 둔다.

- 「장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작」
  - 장편 프로젝트 3편에서 14종 캐릭터의 바디 및 페이셜 리그를 제작하며 서로 다른 캐릭터 요구에 맞는 변형과 컨트롤을 설계했다고 쓴다.
  - 캐릭터 수와 프로젝트 수를 앞에 배치해 제작 규모를 명확히 한다.

- 「PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축」
  - PyMEL·OpenMaya 기반 모듈형 오토 리깅 툴을 개발하여 캐릭터당 리그 제작 리드타임을 10일에서 4일로 단축했다고 쓴다.
  - 이는 엔진 툴 경력의 대체가 아니라, 반복 작업을 파악하고 자동화 도구로 생산성을 개선한 근거로 위치시킨다.

- 「리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성」
  - Maya Python 기반 리그 검수 자동화를 구축해 제작 단계의 오류 확인을 표준화했다고 쓴다.
  - 향후 Unreal 자산 검수 툴 포트폴리오가 완성되면, DCC와 엔진 양쪽에서 검수 자동화를 구현한 경험으로 확장할 수 있다.

- 「Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료」
  - Vellum과 nCloth 기반 의상·헤어 시뮬레이션 120여 샷을 수행하며 변형 문제를 관찰하고 조정한 CFX 경험으로 쓴다.
  - Chaos Cloth 경험이라고 바꾸지 말고, 실시간 Cloth 전환에 활용 가능한 시뮬레이션 문제 해결 기반으로 설명한다.

- 「사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행」
  - 리깅 툴 사용자 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육을 운영한 경험으로 쓴다.
  - 툴을 만드는 역할뿐 아니라 아티스트가 실제로 사용할 수 있도록 문서화·교육·온보딩하는 역할까지 수행했다는 점을 강조한다.

### 면접에서 말할 전직 이유의 뼈대
- 영상 VFX에서 6년간 캐릭터 리깅과 CFX를 맡으며, 캐릭터 변형 품질과 애니메이터 작업성을 동시에 개선하는 일을 해왔다고 시작한다.
- 특히 자동 리깅 툴로 제작 기간을 10일에서 4일로 줄이고, 리그 검수 자동화와 사용자 교육을 진행하면서 캐릭터 제작 파이프라인을 개선하는 일에 강점을 확인했다고 설명한다.
- 실시간 캐릭터 제작으로 옮기려는 이유는 기존의 리그·스키닝·시뮬레이션 지식을 게임 런타임의 제약 안에서 적용하고, 아티스트와 엔진 사이의 작업 흐름을 개선하는 역할로 확장하고 싶기 때문이라고 말한다.
- Unreal 경험은 과장하지 않는다. Control Rig와 걷기·달리기 State Machine을 개인 학습으로 구성한 단계였다고 명확히 밝히고, 현재는 Animation Blueprint 연동, 리타기팅, LOD·인플루언스 최적화, 에디터 툴 제작 결과물로 전환 역량을 검증하고 있다고 답한다.
- 마무리는 영상 VFX의 고품질 캐릭터 제작 경험과 Maya 자동화·문서화 경험을 기반으로, 게임 환경에서는 성능과 반복 가능성까지 책임지는 테크니컬 아티스트가 되겠다는 방향으로 정리한다.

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

- **이어지는 경험:** 영화·시리즈 VFX의 크리처·디지털 더블 캐릭터를 대상으로 바디·페이셜 리그, 스키닝, 보조 변형을 실무 제작한 경험이다. 게임 실시간 엔진 경력의 증거는 아니며, 오프라인 렌더용 VFX 리그와 실시간 게임 리그는 런타임 성능·엔진 제약이 다르다.
- **보완 행동:** 2주 안에 기존 리그 2종을 대상으로 조인트 수, 컨트롤 수, 스킨 인플루언스 수, 리그 생성 시간, 애니메이션 재생 FPS를 기록한 1페이지 리그 브레이크다운 2건을 완성한다. 각 문서에 VFX 오프라인 리그에서 실시간용으로 바꿔야 할 제약을 최소 3개씩 명시해 면접 포트폴리오에 첨부한다.
- **사전 조사 반영:** 유사 공고의 ‘애니메이터 친화적이고 견고한 리그’ 및 Unreal 연동 기대를 참고해, 영상 리깅 경력 충족과 별도로 게임 실시간 전환 갭을 명시하고 결과물 중심 보완 행동을 정했다. 해당 자료는 지원자 경험의 증거로 사용하지 않았다.
- **예상 질문:** 장편 영화 3편의 14종 캐릭터에서 직접 제작한 바디·페이셜 리그의 범위와 본인의 책임은 무엇이었습니까?
  - 답변 방향: “장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작” 경험을 중심으로, 이력서에 기재된 스키닝·corrective blendshape 작업 범위까지 사실대로 설명한다.
- **예상 질문:** VFX용 캐릭터 리그를 게임 런타임 리그로 옮길 때 어떤 성능·엔진 제약을 검증했습니까?
  - 답변 방향: 게임 실무 검증 경험은 이력서에 없음을 명확히 밝히고, 개인 프로젝트의 UE5 Control Rig 학습과 별개로 오프라인 렌더 VFX 리그와 실시간 엔진 리그의 차이를 학습·검증 중이라는 방향으로 답한다.
- **참고:** <https://jobs.workable.com/view/mooofacUhDM39u3cYqdvLW/remote-technical-animator-/-rigger-(maya,-unreal)-in-lisbon-at-magic-media>

### Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 (전환 가능)

- **이어지는 경험:** PyMEL·OpenMaya를 사용한 모듈형 오토 리깅 툴 개발과 Maya Python 리그 검수 자동화는 Maya Python 기반 리깅·애니메이션 툴 개발 요구에 직접 인접한다. 툴의 목적(리그 제작 자동화·검수), 구현에 사용한 두 API, 정량 결과(캐릭터당 10일→4일)는 확인된다. 다만 이는 VFX Maya 파이프라인 경험이며, 게임의 실시간 엔진 런타임 툴 경험과는 다르다.
- **보완 행동:** 3주 안에 Maya에서 cmds, PyMEL, OpenMaya를 각각 최소 1회 이상 사용하는 리그 검수·배치 수정 툴 1개를 구현한다. 샘플 캐릭터 3종에서 검수 항목 10개 이상을 실행하고, 실행 전후 오류 검출 수와 실행 시간을 README 및 데모 영상(3분 이내)에 기록한다. 수정 요청 3건을 이슈 로그로 남겨 최소 2회 버전 업데이트한 결과물을 Git 저장소에 공개한다.
- **사전 조사 반영:** Autodesk 문서를 참고해 cmds는 MEL 명령의 Python 래퍼, PyMEL은 cmds 위의 클래스 계층, OpenMaya는 Maya 플러그인·애플리케이션 개발 API라는 역할 차이를 확인했다. 이를 바탕으로 세 API 각각의 사용 근거가 필요한 요구 사항에서 cmds가 자료 없음이라는 갭과, 세 API를 모두 분리해 검증하는 보완 행동을 정했다. 문서 내용은 지원자 경험의 증거로 사용하지 않았다.
- **예상 질문:** PyMEL과 OpenMaya로 만든 모듈형 오토 리깅 툴에서 각 API를 어떤 작업에 썼고, 10일에서 4일로 단축된 측정 방식은 무엇입니까?
  - 답변 방향: 이력서에 있는 ‘PyMEL과 OpenMaya’, ‘모듈형 오토 리깅 툴’, ‘캐릭터당 리그 제작 기간을 10일에서 4일로 단축’ 사실을 중심으로 설명한다. API별 세부 구현은 이력서에 없으므로 확인 가능한 범위만 답한다.
- **예상 질문:** maya.cmds 사용, 툴 배포 뒤 유지보수, 애니메이터용 툴 개발 경험을 구체적으로 설명해 주시겠습니까?
  - 답변 방향: cmds 사용과 배포 후 유지보수 경험은 이력서상 자료 없음이라고 답한다. 다만 ‘리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성’ 및 ‘사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행’ 경험은 구분하여 설명한다.
- **참고:** <https://help.autodesk.com/cloudhelp/2022/ENU/Maya-Scripting/files/GUID-49701DA7-9224-424D-93F7-EC1DA779C99C.htm>, <https://help.autodesk.com/cloudhelp/2023/ENU/Maya-Tech-Docs/PyMel/index.html>

### Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 (전환 가능)

- **이어지는 경험:** Control Rig와 걷기·달리기 State Machine을 Unreal Engine 5 개인 프로젝트에서 직접 구성한 기초 사례가 있다. 또한 VFX 실무의 바디·페이셜 리그 제작 경험은 캐릭터 컨트롤 설계와 변형 품질을 다룬 인접 경험이다. 다만 이는 개인 학습이며, 오프라인 렌더용 VFX 리그 제작은 게임 런타임에서 Animation Blueprint가 상태·전환과 포즈를 평가하는 작업과 다르다.
- **보완 행동:** 2주 안에 동일 Skeletal Mesh를 대상으로 Animation Blueprint 1개와 Control Rig Asset 1개를 제작한다. Anim Graph에서 Control Rig 노드와 State Machine을 Output Pose까지 연결하고, Idle·Walk·Run 3개 상태 및 전환 규칙 4개 이상을 구성한다. PIE에서 3개 상태 전환과 Control Rig 적용을 재현한 3분 이내 영상 1개, Anim Graph·전환 규칙·Control Rig 연결 화면을 포함한 스크린샷 6장 이상, 전환 조건 표 1개를 포트폴리오에 남긴다.
- **사전 조사 반영:** Epic 문서에서 State Machine은 Animation Blueprint의 Anim Graph에서 상태·전환을 구성해 Output Pose에 연결하는 흐름이고, Control Rig는 Animation Blueprint의 Control Rig 노드로 참조할 수 있음을 확인했다. 이를 기준으로 개인 프로젝트의 Control Rig 및 State Machine 직접 구성은 인정하되, 이력서에 근거가 없는 Animation Blueprint 연동·상태 전환 검증을 gap과 action에 한정해 반영했다.
- **예상 질문:** 개인 프로젝트에서 Control Rig로 만든 이족 보행 캐릭터 컨트롤과 걷기·달리기 State Machine을 각각 어떤 범위로 구성했나요?
  - 답변 방향: 이력서의 ‘Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)’ 범위에서 답한다. VFX 실무에서 ‘장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작’ 경험은 컨트롤 설계의 인접 경험으로만 설명한다.
- **예상 질문:** Animation Blueprint에서 Control Rig를 연결하고 상태 전환을 런타임으로 디버깅한 사례가 있나요?
  - 답변 방향: 이력서에는 Animation Blueprint 구성, Control Rig 노드 연동, 런타임 디버깅 사례가 없음을 명확히 답한다. 없는 경험을 주장하지 않고, 보완 프로젝트에서 Anim Graph 연결 화면·전환 규칙·PIE 재현 영상으로 검증 가능한 결과물을 만들 계획을 설명한다.
- **참고:** <https://dev.epicgames.com/documentation/unreal-engine/state-machines-in-unreal-engine>, <https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>

### 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 (전환 가능)

- **이어지는 경험:** TV 시리즈 캐릭터의 스키닝 실무는 스킨 가중치와 변형 품질을 다룬 인접 경험이며, Unreal Engine 5 개인 프로젝트는 실시간 Skeletal Mesh를 다룰 전환 기반이다. 다만 오프라인 VFX용 스키닝·리그 제작 경험은 실시간 런타임 예산을 맞추는 작업과 동일하지 않다.
- **보완 행동:** 2주 안에 UE5 개인 프로젝트의 이족 보행 캐릭터 1종으로 최적화 전/후 비교 결과물을 만든다. 본 개수와 최대 스킨 인플루언스를 각각 기록해 조정하고, Skeletal Mesh Reduction Plugin 및 LOD Settings로 LOD를 3단계 이상 생성한다. Viewport LOD 메뉴에서 각 LOD를 확인한 스크린샷, LOD별 본 개수·최대 인플루언스·메시 통계 표, 동일 카메라/애니메이션 조건의 전후 성능 측정값을 포트폴리오에 남긴다. 자료에 구체 성능 기준은 없으므로 임의 목표 수치는 정하지 않고 실제 측정값만 제시한다.
- **사전 조사 반영:** 사전 조사에서 Unreal Engine 공식 문서가 Skeletal Mesh Reduction Plugin 활성화, Skeletal Mesh Editor의 LOD Settings에서 LOD 수 지정·Apply Changes, Viewport LOD 메뉴 확인 절차를 제시한 점을 action의 LOD 생성·확인 산출물에 사용했다. 같은 자료에 본 개수·스킨 인플루언스·프레임의 구체 기준이 없으므로 임의 성능 목표 수치를 제시하지 않고 실제 전후 측정값을 기록하도록 했다.
- **예상 질문:** TV 시리즈 캐릭터의 스키닝과 보조 변형 작업에서 어떤 변형 문제를 발견했고, 가중치 또는 corrective blendshape를 어떻게 조정했습니까?
  - 답변 방향: 이력서에 있는 “TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업”을 바탕으로, 실제로 수행한 범위 안에서 변형 품질을 확인하고 수정한 사례를 설명한다. 이력서에 없는 실시간 성능 최적화 수치는 덧붙이지 않는다.
- **예상 질문:** UE5 프로젝트에서 본 개수, 최대 스킨 인플루언스, LOD를 어떤 기준으로 조정했고, 품질과 런타임 성능을 어떻게 전후 비교했습니까?
  - 답변 방향: 현재 이력서에는 Control Rig와 걷기·달리기 State Machine 구성만 있다. 해당 최적화 경험은 없음을 명확히 하고, 지원 전 결과물로 만든다면 LOD별 확인 화면·메시 통계·동일 조건 전후 측정값으로 검증하겠다는 방향으로 답한다.
- **참고:** <https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>

### 모션 캡처 데이터 정리와 리타기팅 경험 (부족)

- **보완 행동:** 2주 안에 서로 다른 스켈레톤 2종을 대상으로 모션 캡처 클립 10개를 정리·리타기팅하는 Unreal Engine 5 포트폴리오를 만든다. 소스/타깃 스켈레톤 매핑 표, 리타기팅 전후 영상, 발 미끄러짐·관절 회전·루프 전환을 확인한 클립별 검수표 10건을 저장한다.
- **예상 질문:** 모션 캡처 원본 데이터를 정리하고 다른 캐릭터 리그로 리타기팅한 사례에서, 스켈레톤 매핑과 결과 검수는 어떻게 했습니까?
  - 답변 방향: 이력서에는 해당 사례가 없으므로 경험이 있다고 답하지 않는다. VFX에서 수행한 바디·페이셜 리그 제작 경험과 개인 프로젝트의 Control Rig 경험을 구분해 설명하고, 리타기팅 실습 결과물로 답변을 보완해야 한다.
- **예상 질문:** 리타기팅 후 발 미끄러짐이나 관절 축 불일치가 발생하면 어떤 기준과 순서로 원인을 분리하겠습니까?
  - 답변 방향: 이력서에는 리타기팅 디버깅 경험이 없다. 리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성 경험을 근거로, 검수 관점은 설명할 수 있으나 실제 리타기팅 해결 사례로 과장하지 않는다.

### Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 (전환 가능)

- **이어지는 경험:** Vellum과 nCloth로 의상·헤어 시뮬레이션 샷을 완료한 경험은 실시간 Chaos Cloth의 의상·헤어 시뮬레이션 문제를 관찰하고 파라미터를 조정하는 인접 실무 경험이다. 다만 VFX의 오프라인 샷 시뮬레이션과 실시간 엔진 시뮬레이션은 실행 환경과 검증 방식이 다르므로, Chaos Cloth 사용 경험으로 동일시할 수는 없다.
- **보완 행동:** 3주 안에 Unreal Engine 5에서 의상 1종과 헤어 요소 1종에 Chaos Cloth를 적용한 데모를 제작한다. cloth painting/weight map 설정 화면, 시뮬레이션 전후 영상, 3개 이상의 변형 문제와 조정 전후를 기록한 디버그 로그를 포함해 포트폴리오 1건으로 공개한다.
- **사전 조사 반영:** 사전 조사에서 Chaos solver의 파티클 기반 의복 시뮬레이션 및 cloth painting 워크플로를 설명한 내용을 사용해 Chaos Cloth 미기재 갭과 포트폴리오 action의 세팅·기록 항목을 정했다. sim mesh·render mesh·weight map·constraint 등 데이터 점검이 변형 오류 디버깅에 관련된다는 포럼 사례를 사용해, 실시간 변형 문제의 조정·기록 필요성을 gap과 action에 반영했다. 단, 이를 지원자의 경험 근거로 사용하지 않았다.
- **예상 질문:** Vellum과 nCloth로 완료한 의상·헤어 시뮬레이션 샷 120여 개에서 변형 품질을 어떤 방식으로 확인하고 조정했습니까?
  - 답변 방향: 이력서에 명시된 Vellum·nCloth 의상·헤어 시뮬레이션 샷 120여 개 완료 사실을 중심으로 설명한다. 이력서에 없는 구체적 세팅·페인팅·문제 해결 사례는 새로 주장하지 않는다.
- **예상 질문:** 오프라인 Vellum·nCloth 경험을 Chaos Cloth가 실행되는 실시간 환경으로 옮길 때, 어떤 차이를 검증해야 합니까?
  - 답변 방향: 오프라인 VFX 샷 시뮬레이션 경험과 실시간 엔진 경험은 구분한다고 밝힌다. Chaos Cloth 실무 경험은 이력서에 없으므로, 지원 전 제작한 데모에서 cloth painting과 변형 문제를 확인한 결과로 보완해야 한다.
- **참고:** <https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>, <https://forums.unrealengine.com/t/intended-workflow-for-resizing-a-chaos-outfit-asset-while-preserving-cloth-simulation/2762838>

### C++ 또는 Blueprint로 엔진 툴을 제작한 경험 (부족)

- **이어지는 경험:** Unreal Engine 5 안에서 Control Rig와 State Machine을 구성한 개인 학습 경험은 엔진 에디터·애니메이션 자산의 기본 사용 맥락으로는 이어질 수 있다. 다만 이는 오프라인 VFX 파이프라인의 Maya 리깅 툴과도 구분되며, C++ 또는 Blueprint로 만든 Unreal 엔진 툴의 제작 경험을 보여주지는 않는다.
- **보완 행동:** 4주 안에 Unreal Engine 5 Editor Utility Widget 또는 C++ Editor 모듈로 애니메이션 자산 일괄 검증·수정 툴 1개를 제작한다. 최소 3개 기능(예: Skeleton 호환성 검사, Animation Sequence 메타데이터 일괄 수정, 검사 결과 CSV 출력)을 구현하고, 30개 이상 자산에서 실행 전후 결과·오류 검출 수·처리 시간을 기록한 데모 영상 1개와 README 1개를 남긴다.
- **예상 질문:** Unreal Engine 5 개인 프로젝트에서 C++ 또는 Blueprint로 에디터용 툴을 직접 제작한 사례가 있습니까? 있다면 툴의 사용자, 기능, 배포·유지보수 방식을 설명해 주세요.
  - 답변 방향: 이력서에는 해당 사례가 없다. Control Rig와 걷기·달리기 State Machine을 구성한 개인 학습 경험까지만 사실대로 설명하고, 이를 엔진 툴 제작 경험으로 과장하지 않는다.
- **예상 질문:** Maya의 오프라인 리깅 파이프라인 툴 경험을 실시간 Unreal 에디터 툴 개발로 옮길 때, 어떤 차이를 검증하겠습니까?
  - 답변 방향: PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발했고 캐릭터당 리그 제작 기간을 10일에서 4일로 단축한 경험을 들어, 작업 반복을 줄이는 문제 정의 방식은 설명할 수 있다. 단, Unreal C++·Blueprint 툴 구현과 실시간 엔진 내 배포·유지보수 경험은 이력서에 없음을 분명히 한다.

### 아티스트 대상 툴 문서화와 교육 경험 (충족)

- **보완 행동:** 지원 전 2주 안에 비식별화한 리깅 툴 사용자 가이드 1개(설치·실행·오류 대응·FAQ 포함, 6~8쪽)와 60분 교육용 슬라이드 1세트(15장 이상)를 포트폴리오로 정리하고, 애니메이터 사용자 3명 이상의 피드백을 받아 최소 5개 항목을 반영한 변경 이력을 남긴다.
- **예상 질문:** 애니메이터 20명을 대상으로 진행한 분기별 교육에서 어떤 리깅 툴 기능을 어떤 순서로 가르쳤고, 사용자가 실제 작업에서 겪던 문제를 어떻게 반영했나요?
  - 답변 방향: 사내 리깅 툴 사용 문서를 작성했고 애니메이터 20명을 대상으로 분기별 교육을 진행한 사실을 중심으로, 문서와 교육을 연계한 방식만 설명한다. 이력서에 없는 커리큘럼, 만족도, 사용 지표는 사실처럼 단정하지 않는다.
- **예상 질문:** 문서와 교육이 있었는데도 사용자가 툴을 잘못 쓰거나 오류를 재현하지 못할 때, 게임 엔진처럼 실시간 제약이 있는 환경의 사용자 지원 문서는 어떻게 보완하겠습니까?
  - 답변 방향: 오프라인 VFX의 사내 리깅 툴 문서·교육 경험은 직접 근거로 들되, 실시간 엔진용 지원 경험은 이력서에 없음을 명확히 한다. 입사 전 비식별 사용자 가이드와 FAQ·오류 대응 흐름을 결과물로 보완하겠다는 계획으로 답한다.