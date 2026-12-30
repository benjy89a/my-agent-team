# 이력서 갭 분석과 면접 대비

## 갭 표

| 요구 사항 | 판정 | 이력서 근거 | 갭 |
| --- | --- | --- | --- |
| 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 | 충족 | 영화·시리즈 VFX 회사에서 6년간 크리처와 디지털 더블의 리깅과 CFX를 담당했습니다. / ### 가상VFX스튜디오 A / 리깅 & CFX 아티스트 / 2022.03 ~ 현재 / - 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 / ### 가상VFX스튜디오 B / 주니어 리깅 아티스트 / 2020.01 ~ 2022.02 / - TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 | - |
| Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 | 전환 가능 | PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축 / - 리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성 / Maya, Houdini, Python, PyMEL, OpenMaya, Vellum, nCloth, ShotGrid | maya.cmds 사용 여부가 이력서에 없고, 애니메이션 워크플로용 툴의 개발 사례도 확인되지 않는다. 툴의 코드 구조, 배포 방식, 실제 사용자 피드백에 따른 유지보수 사례 역시 이력서 문구만으로는 확인할 수 없다. |
| Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서에는 Animation Blueprint를 실제로 구성·수정한 근거, Control Rig를 Anim Graph에 연결한 근거, 상태 전이 조건·블렌딩·포즈 덮어쓰기 문제를 디버깅한 근거가 없다. Control Rig와 State Machine도 ‘간단한’ 개인 학습 프로젝트로만 제시되어, 게임 프로젝트에서의 활용 깊이와 런타임 성능 고려를 확인할 수 없다. |
| 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 | 전환 가능 | TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업 / - Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서·포트폴리오에는 본 개수 축소, 최대 스킨 인플루언스 제한, LOD 생성·LOD별 본 제거를 실제 수행한 사례가 없다. 또한 LOD별 비용 측정 결과, 측정 도구 사용, 전후 수치, 런타임 검증 근거가 없다. |
| 모션 캡처 데이터 정리와 리타기팅 경험 | 전환 가능 | 장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작 / - Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 모션 캡처 데이터 정제(노이즈·접지·루프 등), 리타기팅 설정 및 결과 검수, 변환 오류 해결 사례가 이력서에 없다. UE5 프로젝트도 Control Rig와 State Machine 구성만 명시되어 있어 모션 캡처 활용 여부를 확인할 수 없다. |
| Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 | 전환 가능 | Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료 / Maya, Houdini, Python, PyMEL, OpenMaya, Vellum, nCloth, ShotGrid | Chaos Cloth 또는 다른 실시간 의상·헤어 솔버, Unreal 내 cloth painting, 충돌·시뮬레이션 설정, 성능 측정 및 품질·성능 트레이드오프를 수행한 이력서 근거가 없다. |
| C++ 또는 Blueprint로 엔진 툴을 제작한 경험 | 전환 가능 | Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월) | 이력서에는 C++ 사용 근거가 없고, Blueprint를 사용했다는 명시적 근거도 없다. UE5 개인 프로젝트는 캐릭터 컨트롤과 State Machine 구성 사례일 뿐, 다른 사용자를 위한 엔진 툴의 사용자·목적, Editor Utility Widget/Blueprint 등 구현 방식, 배포·운영·개선 사례가 확인되지 않는다. Maya용 PyMEL·OpenMaya 및 Maya Python 스크립트는 엔진 툴 경험으로 볼 수 없다. |
| 아티스트 대상 툴 문서화와 교육 경험 | 충족 | 사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행 | 사내 문서의 구체적 형태(매뉴얼·가이드·온보딩 자료 여부), 교육에서 맡은 역할(데모·실습·질의응답 등), 툴 도입·활용 개선 결과(문의 감소·사용률·작업시간 등)는 이력서에서 확인되지 않는다. |

## 전직 전략

### 한 줄 진단
- 지금 지원은 가능하다. 영상 VFX 리깅 6년, Maya 자동화, 아티스트 교육 경험은 강점이지만, 가장 큰 걸림돌은 **UE5 실시간 캐릭터 파이프라인을 실제 결과물·측정값으로 증명하지 못한 점**이다. 특히 Animation Blueprint·리타기팅·LOD/스킨 비용·Chaos Cloth·Blueprint 엔진 툴이 각각 분절되어 있다.

### 먼저 메울 갭 3개
1. **UE5 애니메이션 파이프라인: Animation Blueprint·Control Rig·리타기팅**
   - 가장 먼저 메운다. 현재 UE 경험은 Control Rig와 간단한 State Machine 학습에 머물러 있고, 공고의 핵심인 런타임 애니메이션 시스템 활용을 보여 줄 근거가 부족하다.
   - 하나의 데모에서 걷기·달리기·점프 State Machine, Blend Space, Anim Graph의 Control Rig 기반 발 접지 IK를 구성한다.
   - 공개 모션 캡처 클립 3개를 리타기팅하고, 발 미끄러짐·관절 꺾임·루프 불연속의 수정 전후를 남긴다.
   - 상·하체 포즈 충돌을 재현해 Layered Blend per Bone 또는 캐시 포즈로 해결한 사례를 포함한다. 이 결과물이 있어야 VFX 리거가 게임 애니메이션 시스템으로 전환할 준비가 되었다는 점을 보일 수 있다.

2. **실시간 캐릭터 최적화와 Chaos Cloth 검증**
   - 두 번째다. 스키닝과 오프라인 의상·헤어 시뮬레이션 경험은 충분하지만, 이를 실시간 프레임 예산 안에서 판단한 경험은 증명되지 않는다.
   - 같은 UE5 캐릭터에서 LOD 0~3, 본 제거, 최대 스킨 인플루언스 제한을 적용하고 LOD별 본 수·삼각형 수·인플루언스와 `SkeletalMeshReport`, `stat GPUSkinCache`, `ProfileGPU` 결과를 기록한다.
   - 의상 1벌에는 Chaos Cloth를 적용해 cloth painting 영역, 충돌 설정, 관통·떨림·신축 수정 전후를 제시한다.
   - 시뮬레이션 설정 2안의 프레임 시간 또는 FPS를 비교한다. 품질만이 아니라 성능과의 트레이드오프를 설명할 수 있어야 한다.

3. **Blueprint 기반 아티스트용 엔진 툴**
   - 세 번째다. Maya Python 툴 개발은 강한 기반이지만, C++ 또는 Blueprint로 만든 UE 엔진 툴의 증거는 없다. C++를 새로 넓게 학습하기보다 기존 자동화 강점을 Blueprint Editor Utility Widget으로 옮기는 편이 효율적이다.
   - Skeletal Mesh·Animation Sequence를 선택하면 소켓 누락, 에셋 네이밍, 필수 애님 커브를 일괄 검사하고 CSV로 내보내는 툴을 만든다.
   - 30개 테스트 에셋의 검사 결과, README, 3분 데모, 수동 점검 대비 시간을 남긴다.
   - 위 1번의 애니메이션 데모 에셋을 검사 대상으로 사용하면, 포트폴리오가 개별 연습이 아니라 하나의 캐릭터 파이프라인 사례로 보인다.

### 이력서에서 앞세울 경험
- 리깅 실무 경력은 영상 경력을 숨기지 말고 게임 캐릭터 리깅의 기반으로 전환한다.  
  - 원문: 「장편 영화 3편에서 크리처와 디지털 더블 캐릭터 14종의 바디·페이셜 리그 제작」  
  - 게임 TA식 표현: 장편 프로젝트의 크리처·디지털 더블 14종에 대해 바디·페이셜 리그를 구축하고, 캐릭터별 변형 요구에 맞춘 컨트롤과 스키닝 워크플로를 설계.
- 자동화 성과는 가장 위에 배치한다. 이는 단순 리거보다 파이프라인을 개선하는 TA 역량을 보여 주는 가장 강한 정량 근거다.  
  - 원문: 「PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발해 캐릭터당 리그 제작 기간을 10일에서 4일로 단축」  
  - 게임 TA식 표현: PyMEL·OpenMaya 기반 모듈형 오토 리깅 툴을 개발해 캐릭터 리그 제작 리드타임을 10일에서 4일로 단축하고, 반복 리깅 작업을 표준화.
- 검수 자동화 경험은 애니메이션 파이프라인 품질 관리로 연결한다.  
  - 원문: 「리그 검수 항목을 자동으로 확인하는 Maya Python 스크립트 작성」  
  - 게임 TA식 표현: Maya Python 기반 리그 검수 자동화를 구축해 애니메이터 전달 전 반복 오류를 확인하는 품질 관리 절차를 지원.
- 시뮬레이션 경험은 Chaos Cloth 경력으로 과장하지 않고, 실시간 전환의 인접 전문성으로 쓴다.  
  - 원문: 「Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료」  
  - 게임 TA식 표현: Vellum·nCloth 기반 의상 및 헤어 시뮬레이션 샷 120여 건을 완료하며 충돌, 변형 품질, 아티스트 피드백 기반 수정 워크플로를 수행.
- 협업·교육 경험은 툴 배포 역량으로 강조한다.  
  - 원문: 「사내 리깅 툴 사용 문서를 작성하고 애니메이터 20명을 대상으로 분기별 교육 진행」  
  - 게임 TA식 표현: 리깅 툴 사용자 문서를 작성하고 애니메이터 20명을 대상으로 정기 교육을 운영해 툴 도입과 현업 활용을 지원.
- UE5 개인 학습은 경력처럼 쓰지 않는다. 완성 후에는 별도 `Real-time Character Technical Project` 섹션을 만들어 Control Rig, Animation Blueprint, 리타기팅, LOD, Chaos Cloth, Blueprint 검수 툴을 산출물과 함께 명확히 구분한다.

### 면접에서 말할 전직 이유의 뼈대
- **출발점:** 영화·시리즈 VFX에서 캐릭터 리깅, 스키닝, 보조 변형, 의상·헤어 시뮬레이션을 수행하며 애니메이터가 안정적으로 사용할 수 있는 캐릭터 시스템과 변형 품질을 다뤘다.
- **전환 동기:** 반복 제작 업무를 줄이기 위해 Maya Python과 모듈형 오토 리깅 툴을 만들면서, 개별 샷 작업뿐 아니라 아티스트의 작업 흐름과 파이프라인을 개선하는 역할에 강점을 확인했다.
- **게임으로 옮길 수 있는 기반:** 리그 설계, 스키닝, 변형 문제 해결, 시뮬레이션, 자동화, 사용자 문서화·교육은 게임 TA 업무와 맞닿아 있다.
- **부족한 부분의 인정:** 오프라인 VFX 경험을 실시간 최적화 경험으로 포장하지 않는다. UE5에서 Animation Blueprint·리타기팅·LOD·Chaos Cloth·Blueprint 툴을 별도 프로젝트로 검증하며 전환 역량을 쌓고 있다고 설명한다.
- **입사 후 기여:** 애니메이터가 사용하기 쉬운 리그와 검수·자동화 도구를 만들고, 캐릭터 품질과 런타임 제약 사이의 균형을 팀과 함께 관리하는 방향으로 기여하겠다고 마무리한다.

## 사전 조사

**비슷한 공고: 언리얼 엔진 기반 게임 테크니컬 아티스트·캐릭터 리거 채용에서 반복적으로 요구되는 파이프라인, 협업, 최적화 역량은 무엇인가?**

- 동일한 Magic Media 채용 공고를 게재한 3개 결과에서, Maya로 사실적·세미사실적 캐릭터용으로 애니메이터가 사용하기 쉬운 견고한 리그를 만들고, 고품질 디포메이션과 Unreal Engine 통합을 보장하는 역량을 요구한다. (<https://jobs.workable.com/view/mooofacUhDM39u3cYqdvLW/remote-technical-animator-/-rigger-(maya,-unreal)-in-lisbon-at-magic-media>, <https://www.studiomate.com/jobs/theirstack_933559427>, <https://sigma.world/projects/igaming-careers/product-design/technical-animator-rigger-maya-unreal/>)
- Magic Media의 해당 공고는 클라이언트 내부 팀에 완전히 임베디드되어 일하는 형태를 명시해, 내부 팀과의 협업 환경을 제시한다. (<https://jobs.workable.com/view/mooofacUhDM39u3cYqdvLW/remote-technical-animator-/-rigger-(maya,-unreal)-in-lisbon-at-magic-media>, <https://www.studiomate.com/jobs/theirstack_933559427>)
- 동일 공고를 게재한 SigmaPlay 결과에서는 캐릭터 리그를 구축하고 유지보수하는 업무를 명시한다. (<https://sigma.world/projects/igaming-careers/product-design/technical-animator-rigger-maya-unreal/>)
- 검색어: `Unreal technical animator job Maya rigging requirements`

**기술 기대 수준: Maya Python(cmds, PyMEL, OpenMaya)으로 리깅·애니메이션 툴을 개발할 때 실무 3년 이상 지원자에게 기대되는 기능 범위와 코드 품질은 어느 수준인가?**

- Autodesk 문서상 maya.cmds는 MEL 명령의 Python 래퍼이고, PyMEL은 cmds 위에 클래스 계층을 구성해 더 간결하고 직관적으로 동작하도록 만든다. maya.OpenMaya(Python API 1.0)와 maya.api.OpenMaya(Python API 2.0)는 Maya 플러그인·애플리케이션 개발에 쓰인다. 다만 이 자료들은 실무 3년 이상 지원자에게 요구되는 리깅·애니메이션 툴의 기능 범위나 코드 품질 기준을 제시하지는 않는다. (<https://help.autodesk.com/cloudhelp/2027/ENU/Maya-Scripting/files/GUID-49701DA7-9224-424D-93F7-EC1DA779C99C.htm>, <https://help.autodesk.com/cloudhelp/2023/ENU/Maya-Tech-Docs/PyMel/index.html>)
- PyMEL 프로젝트 저장소는 목표로 간결하고 읽기 쉬운 코드, 클래스 계층·하위 모듈을 통한 구조화, HTML 및 내장 help()로 접근 가능한 문서화를 제시한다. 이는 해당 오픈소스 프로젝트의 설계 목표이며, 채용 지원자 일반의 경력별 요구사항은 아니다. (<https://github.com/LumaPictures/pymel>)
- 검색어: `Maya Python rigging tools cmds PyMEL OpenMaya pipeline` / `Maya Python 리깅 애니메이션 툴 개발 경력 3년 채용 공고`

**기술 기대 수준: 액션 RPG의 Unreal Engine Animation Blueprint, Control Rig, State Machine은 실무에서 어느 수준까지 구성·디버깅·최적화할 수 있어야 하는가?**

- Epic Games 문서는 Animation Blueprint의 모든 기능에 성능 비용이 있으며, 블렌드·IK·물리 시뮬레이션도 성능 예산을 사용한다고 설명한다. 특히 Event Graph 로직은 대체로 가장 비용이 크고 매 Tick 게임 스레드에서 순차 평가되므로, Event Graph를 줄이고 가능한 로직을 병렬 평가 가능한 Thread Safe 함수로 옮기는 최적화까지 다룰 수 있어야 한다는 준비 기준으로 삼을 수 있다. (<https://dev.epicgames.com/documentation/unreal-engine/animation-optimization-in-unreal-engine>)
- Epic Games 문서상 Control Rig는 Anim Graph의 Control Rig 노드로 Animation Blueprint에 연결하여, 지면 정렬이나 접점 같은 기능을 절차적으로 게임플레이 제어하는 데 사용된다. 동일 Skeletal Mesh용 Control Rig Asset과 Animation Blueprint Asset이 전제되며, 입력 포즈·커브 전달, 로컬/글로벌 공간 포즈 전달, 초기 Transform 및 입력 포즈 리셋 설정을 구성할 수 있다. (<https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>)
- Unreal Engine 포럼의 한 답변에서는 State Machine과 Control Rig를 함께 쓸 때 특정 상·하체 동작을 적용하려면 캐시와 `Layered Blend per Bone`을 사용할 수 있다고 제안하며, Control Rig에서 사지 IK를 적용하면 idle 동작을 덮어쓰는 현상은 자연스러울 수 있다고 설명한다. 따라서 이 조합에서 포즈 덮어쓰기·블렌딩 문제를 확인하고 분리하는 디버깅 사례로 볼 수 있다. (<https://forums.unrealengine.com/t/how-to-layer-control-rig-with-a-state-machine/2068178>)
- 검색어: `Unreal Engine Animation Blueprint Control Rig state machine optimization`

**기술 기대 수준: 실시간 캐릭터에서 본 개수, 스킨 인플루언스, LOD를 최적화할 때 요구되는 측정 지표와 구현 방식은 무엇인가?**

- Unreal Engine 5.8 기준 커뮤니티 튜토리얼 1건은 캐릭터 스켈레탈 메시 비용을 LOD별로 측정하는 도구로 `SkeletalMeshReport`, `a.VisualizeLODs`, `stat GPUSkinCache`, `ProfileGPU`를 제시한다. 이 자료는 본을 픽셀 단위로 판단하고, 섹션·모프 타깃·GPU 스킨 캐시 버퍼의 캐릭터당 비용도 점검 대상으로 든다. (<https://forums.unrealengine.com/t/community-tutorial-skeletal-mesh-cost-in-unreal-lod-by-lod-bones-influences-morph-targets-and-the-skin-cache/2889995>)
- 같은 튜토리얼 1건은 LOD가 캐릭터의 삼각형 수는 줄이지만 본 수를 자동으로 줄이지 않는다고 설명한다. LOD별 비용을 낮추기 위해 LOD에서 평가할 본을 정하고 본 제거를 수행하며, 물리 바디와 소켓 때문에 일부 본이 다시 포함될 수 있음을 확인하도록 안내한다. (<https://forums.unrealengine.com/t/community-tutorial-skeletal-mesh-cost-in-unreal-lod-by-lod-bones-influences-morph-targets-and-the-skin-cache/2889995>)
- Unreal Engine 공식 문서는 Skeletal Mesh Editor의 LOD Settings에서 `Number of LODs`로 생성할 LOD 수를 지정하고 Apply Changes로 생성하는 방식을 제시한다. 예를 들어 4개를 생성하면 LOD 0은 최고 품질 원본 메시이고, LOD 1부터 단계적으로 품질이 낮아져 LOD 3이 최저 품질이 된다. 생성에는 Skeletal Mesh Reduction Plugin을 `SkeletalMeshReduction`으로 활성화해야 하며, 외부 DCC에서 만든 LOD도 사용할 수 있지만 재생성하면 기존 LOD를 덮어쓴다. (<https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>)
- 검색어: `Unreal Engine skeletal mesh bone influences LOD optimization`

**기술 기대 수준: 모션 캡처 리타기팅과 Chaos Cloth 기반 의상·헤어 시뮬레이션은 캐릭터 테크니컬 아티스트 실무에서 어떤 파이프라인 지식을 요구하는가?**

- Epic Developer Community의 2개 튜토리얼은 Chaos Cloth 실무 준비 범위로 실시간 히어로 에셋과 시네마틱 시퀀스를 위한 고품질 의상 시뮬레이션, 그리고 효율성과 시각적 충실도를 함께 고려하는 프로덕션용 파이프라인을 제시한다. (<https://dev.epicgames.com/community/learning/tutorials/MZeq/unreal-engine-fortnite-chaos-cloth-demystified-a-zero-to-hero-guide-to-chaos-cloth>)
- Epic의 Chaos Cloth 도구 개요는 Unreal Engine이 의상 파티클 시뮬레이션을 담당하는 저수준 clothing solver인 Chaos solver를 사용하며, Chaos Cloth 시뮬레이션을 맞춤화하기 위한 cloth painting 워크플로를 다룬다고 설명한다. (<https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>)
- 검색어: `Unreal Engine mocap retargeting Chaos Cloth character pipeline`

## 항목별 준비

### 게임 또는 영상 분야 캐릭터 리깅 실무 경력 3년 이상 (충족)

- **이어지는 경험:** 영상 VFX 분야에서 2020.01부터 현재까지 캐릭터 리깅 업무를 했고, 장편 영화·TV 시리즈에서 바디·페이셜 리그, 스키닝, 보조 변형을 직접 수행한 근거가 있다. JD는 게임 또는 영상 분야의 경력을 요구하므로 영상 분야 경력으로 직접 충족한다.
- **보완 행동:** 2주 안에 장편 영화 캐릭터 리그 2종을 대상으로 맡은 범위(바디·페이셜·스키닝·보조 변형), 리그 컨트롤 수와 애니메이터 전달 전 검수 항목을 담은 익명화 포트폴리오 브레이크다운 2페이지를 만든다. 각 사례에 전·후 변형 비교 영상 1개씩, 총 2개를 첨부한다.
- **예상 질문:** 장편 영화 3편의 14종 캐릭터에서 직접 제작한 바디·페이셜 리그의 범위와 본인이 해결한 변형 문제를 사례 하나로 설명해 주세요.
  - 답변 방향: 장편 영화 3편에서 크리처와 디지털 더블 14종의 바디·페이셜 리그를 제작한 사실을 중심으로 답하고, 이력서에 기재된 범위를 넘는 프로젝트명·기술 결과는 단정하지 않는다.
- **예상 질문:** 영상 VFX 리그를 게임 애니메이션 환경으로 옮길 때, 본인의 실무에서 아직 검증되지 않은 제약은 무엇인가요?
  - 답변 방향: 이력서에는 VFX 영화·TV 리깅 경험과 Unreal Engine 개인 학습만 있으므로, 실시간 게임 런타임에서의 리그 제약·검증 경험은 이력서상 제시되지 않았다고 명확히 답한다.

### Maya Python(cmds, PyMEL, OpenMaya) 기반 리깅·애니메이션 툴 개발 경험 (전환 가능)

- **이어지는 경험:** PyMEL·OpenMaya를 사용해 모듈형 오토 리깅 툴을 개발했고, 리그 제작 기간을 캐릭터당 10일에서 4일로 줄인 정량 결과가 있다. 별도로 리그 검수 자동화 Maya Python 스크립트도 작성했으므로, Maya Python 기반 리깅 워크플로 자동화 경험은 직접 이어진다. 다만 이력서에는 애니메이션 툴 개발 사례와 maya.cmds 사용 사실이 명시되지 않았다.
- **보완 행동:** 3주 안에 maya.cmds, PyMEL, OpenMaya를 각각 최소 1회 이상 사용하는 Maya 리그 검수·애니메이션 준비 툴 1개를 제작한다. README에 API별 사용 위치와 실행 절차를 명시하고, 검수 규칙 10개·자동 수정 또는 선택 기능 3개·테스트 캐릭터 2종의 실행 캡처를 저장소에 남긴다.
- **사전 조사 반영:** Autodesk 자료를 API별 용도 확인에 사용했다. maya.cmds는 MEL 명령의 Python 래퍼이고 PyMEL·OpenMaya는 별도 계층/API이므로, 이력서에 명시된 PyMEL·OpenMaya 경험과 명시되지 않은 maya.cmds 경험을 구분해 gap과 action을 정했다. PyMEL 저장소의 구조화·문서화 목표는 README에 API별 사용 위치와 실행 절차를 남기는 action의 기준으로만 사용했다.
- **예상 질문:** PyMEL과 OpenMaya로 만든 모듈형 오토 리깅 툴에서 모듈의 책임 범위, 입력값, 그리고 10일에서 4일로 단축한 측정 방식을 설명해 주세요.
  - 답변 방향: PyMEL과 OpenMaya로 모듈형 오토 리깅 툴을 개발했고 캐릭터당 리그 제작 기간을 10일에서 4일로 단축했다는 이력서 사실을 중심으로 설명한다. 이력서에 없는 모듈 수나 배포 구조는 추정하지 않는다.
- **예상 질문:** maya.cmds를 사용한 구현, 애니메이션 툴 개발, 사용자 피드백 기반 유지보수 경험을 보여줄 수 있나요?
  - 답변 방향: 이력서에는 PyMEL·OpenMaya 기반 오토 리깅 툴과 리그 검수 Maya Python 스크립트만 명시되어 있으며, maya.cmds·애니메이션 툴·유지보수 사례는 기재되어 있지 않다고 답한다. 보완용 결과물로 해당 공백을 검증 가능하게 만들 계획을 제시한다.
- **참고:** <https://help.autodesk.com/cloudhelp/2027/ENU/Maya-Scripting/files/GUID-49701DA7-9224-424D-93F7-EC1DA779C99C.htm>, <https://help.autodesk.com/cloudhelp/2023/ENU/Maya-Tech-Docs/PyMel/index.html>, <https://github.com/LumaPictures/pymel>

### Unreal Engine 애니메이션 시스템(Animation Blueprint, Control Rig, State Machine) 활용 경험 (전환 가능)

- **이어지는 경험:** 개인 프로젝트에서 Unreal Engine 5의 Control Rig를 직접 만들고 걷기·달리기 State Machine을 구성했으므로, 요구된 세 시스템 중 Control Rig와 State Machine의 기초 구성 경험은 있다. 6년간의 크리처·디지털 더블 리깅 경험은 컨트롤 설계와 포즈 변형 원리를 이해하는 기반이 되어, 오프라인 렌더용 DCC 리그를 실시간 런타임 애니메이션 그래프로 전환·검증하는 학습을 뒷받침한다. 다만 VFX의 오프라인 샷 제작 경험은 게임 런타임에서 Animation Blueprint가 포즈를 평가·블렌딩하는 경험과 동일하지 않다.
- **보완 행동:** 4주 안에 UE5 데모 프로젝트 1개를 완성한다. 걷기·달리기·점프를 포함한 State Machine 1개와 Blend Space 1개를 Animation Blueprint에 구성하고, 동일 Skeletal Mesh의 Control Rig 노드를 Anim Graph에 연결해 발 접지 IK를 구현한다. 상·하체 포즈가 충돌하는 장면 1개를 재현한 뒤 Layered Blend per Bone 또는 캐시 포즈로 해결 전/후 영상 각 30초와 그래프 캡처 5장 이상을 포트폴리오에 남긴다. 3개 상태를 10회씩 전이 테스트해 전이 실패 0건을 기록하고, Animation Blueprint Profiler 또는 관련 프로파일링 화면 캡처 1장을 첨부해 변경 전후 평가 비용을 확인한다.
- **사전 조사 반영:** 갭과 보완 행동의 검증 기준에 Epic 문서를 사용했다. Control Rig를 Animation Blueprint의 Anim Graph 노드로 연결할 수 있다는 문서를 근거로 Anim Graph 연결 산출물을 정했고, Animation Blueprint의 블렌드·IK·Event Graph에 성능 비용이 있다는 문서를 근거로 포트폴리오에서 런타임 평가 비용 확인 화면을 남기도록 했다. 이는 JD에 성능을 별도 필수 요건으로 추가한 것이 아니라, 구성 결과를 검증하는 보완 기준으로만 사용했다.
- **예상 질문:** 개인 프로젝트에서 Control Rig로 만든 이족 보행 컨트롤과 걷기·달리기 State Machine의 상태, 전이 조건, 각 상태의 입력 애니메이션을 구체적으로 설명해 주세요.
  - 답변 방향: 이력서에 있는 사실인 ‘Unreal Engine 5’, ‘Control Rig’, ‘이족 보행 캐릭터의 컨트롤’, ‘간단한 걷기·달리기 State Machine’, ‘개인 학습, 2개월’ 범위에서 실제로 구성한 요소와 학습 범위를 구체적으로 설명한다. 이력서에 없는 Animation Blueprint 구성이나 실무 배포 경험은 주장하지 않는다.
- **예상 질문:** Animation Blueprint의 Anim Graph에서 Control Rig와 State Machine 포즈를 연결했을 때 포즈 덮어쓰기나 블렌딩 문제가 발생하면 어떤 방식으로 재현·분리·수정하겠습니까? 또 런타임 비용은 어떻게 확인하겠습니까?
  - 답변 방향: 현재 이력서에는 해당 디버깅·성능 검증 경험이 없음을 먼저 분명히 하고, 보완 프로젝트에서 Control Rig 노드 연결, 캐시 포즈·본 단위 레이어 블렌딩 비교, 프로파일링 캡처로 검증하겠다는 계획으로 답한다. VFX 리깅 경험은 포즈와 컨트롤 원리 이해의 기반으로만 언급한다.
- **참고:** <https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-animation-blueprints-in-unreal-engine>, <https://dev.epicgames.com/documentation/unreal-engine/animation-optimization-in-unreal-engine>

### 실시간 렌더링 환경에서 본 개수, 스킨 인플루언스, LOD를 최적화한 경험 (전환 가능)

- **이어지는 경험:** TV 시리즈 캐릭터의 스키닝 실무 경험은 본-버텍스 가중치와 변형 품질을 다룬 인접 경험이며, Unreal Engine 5 개인 프로젝트는 엔진 내 스켈레탈 캐릭터 자산을 다뤄 본 경험이다. 다만 VFX의 오프라인 렌더링용 스키닝·변형 작업은 실시간 프레임 예산과 GPU 스킨 비용을 직접 최적화하는 업무와 다르므로, 이를 실시간 최적화 경력으로 표현할 수는 없다.
- **보완 행동:** 2주 안에 UE5 테스트 캐릭터 1종으로 LOD 0~3 4단계를 만들고, 각 LOD의 본 수·최대 스킨 인플루언스·삼각형 수를 표로 기록한다. LOD 1~3에서 평가 불필요 본 제거와 인플루언스 제한을 각각 적용한 전후를 비교하고, `SkeletalMeshReport`, `stat GPUSkinCache`, `ProfileGPU` 캡처를 LOD별 최소 1장씩(총 4장 이상) 남긴다. 물리 바디·소켓으로 다시 포함된 본이 있는지도 1회 이상 점검해 포트폴리오에 명시한다.
- **사전 조사 반영:** 사전 조사의 Unreal Skeletal Mesh 비용 자료를 gap과 action에 사용했다. LOD가 삼각형 수를 줄여도 본 수를 자동으로 줄이지 않는다는 점을 갭 판단에 반영했고, LOD별 본 제거와 `SkeletalMeshReport`, `stat GPUSkinCache`, `ProfileGPU`를 활용한 전후 측정·검증 계획을 action에 반영했다. 공식 LOD 문서의 LOD 0~3 단계 개념도 4단계 결과물 계획에 사용했다.
- **예상 질문:** TV 시리즈 캐릭터의 스키닝과 보조 변형 작업에서 본 배치·가중치·변형 품질을 어떤 기준으로 검수했고, 문제가 생긴 사례를 어떻게 수정했습니까?
  - 답변 방향: 이력서에 있는 “TV 시리즈 캐릭터의 스키닝과 보조 변형(corrective blendshape) 작업”을 중심으로, 실제 수행 범위를 사실대로 설명한다. 본 수 축소나 실시간 비용 최적화를 했다고 확대하지 않는다.
- **예상 질문:** 실시간 환경에서 LOD는 자동으로 본 수를 줄이지 않는데, 본 제거·스킨 인플루언스 관리의 전후 비용을 어떤 도구와 지표로 검증하겠습니까?
  - 답변 방향: 이력서에는 해당 최적화·측정 경험이 없음을 분명히 하고, 개인 UE5 프로젝트를 기반으로 보완 계획을 설명한다. `SkeletalMeshReport`, `stat GPUSkinCache`, `ProfileGPU`로 LOD별 본 수·인플루언스·스킨 캐시/GPU 비용을 전후 비교하겠다고 답한다.
- **참고:** <https://forums.unrealengine.com/t/community-tutorial-skeletal-mesh-cost-in-unreal-lod-by-lod-bones-influences-morph-targets-and-the-skin-cache/2889995>, <https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-lods-in-unreal-engine?lang=en-US>

### 모션 캡처 데이터 정리와 리타기팅 경험 (전환 가능)

- **이어지는 경험:** 바디·페이셜 리그 제작 경험은 대상 스켈레톤의 구조와 컨트롤 설계에, UE5 Control Rig·State Machine 개인 프로젝트는 게임 엔진의 스켈레탈 애니메이션 자산을 다루는 기초에 이어진다. 다만 이는 오프라인 VFX 리깅 및 제한적인 개인 학습 경험이며, 모션 캡처 원본 데이터를 정리하거나 소스·타깃 스켈레톤 간 리타기팅을 수행한 증거는 아니다.
- **보완 행동:** 2주 안에 공개 모션 캡처 클립 3개를 UE5 이족 캐릭터 1종에 리타기팅하고, 각 클립의 리타기팅 전·후 영상과 소스/타깃 스켈레톤 설정 캡처를 포함한 포트폴리오 1건을 완성한다. 클립별로 발 미끄러짐·관절 꺾임·루프 불연속을 최소 1건씩 기록해 총 3건 이상 수정 전후를 제시한다.
- **예상 질문:** 이력서의 이족 보행 Control Rig 및 걷기·달리기 State Machine 프로젝트에서 사용한 스켈레톤 구조와 애니메이션 자산 연결 방식을 구체적으로 설명해 주세요.
  - 답변 방향: 개인 프로젝트에서 수행한 “Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성”의 범위만 설명하고, 모션 캡처 리타기팅을 했다고 확대하지 않는다.
- **예상 질문:** 모션 캡처 원본의 발 미끄러짐이나 소스·타깃 골격 차이로 인한 포즈 오류를 어떻게 정제·리타기팅·검수하겠습니까?
  - 답변 방향: 이력서에는 해당 문제를 직접 해결한 사례가 없음을 분명히 하고, 리그 제작 경험으로 얻은 스켈레톤 이해와 UE5 개인 학습을 바탕으로 포트폴리오 액션에서 검증하겠다는 계획으로 답한다.

### Chaos Cloth 등 실시간 의상·헤어 시뮬레이션 경험 (전환 가능)

- **이어지는 경험:** Houdini Vellum과 Maya nCloth로 의상·헤어 시뮬레이션 샷을 120여 개 완료한 경험은 의상·헤어의 동적 거동을 만들고 샷 단위로 결과를 완성한 직접적인 인접 경험이다. 그러나 이는 영화·시리즈 VFX의 오프라인 시뮬레이션 워크플로로 읽히며, 프레임 예산 안에서 실행되는 Unreal의 실시간 Chaos Cloth와는 솔버 운용·품질 검수 기준이 다르다.
- **보완 행동:** 3주 안에 UE5에서 의상 1벌을 Chaos Cloth로 구성하고 cloth painting 결과(최소 3개 영역)와 충돌 설정을 캡처한 포트폴리오 1건을 만든다. 동일 시퀀스에서 시뮬레이션 설정 2안을 비교해 30초 플레이 영상 2개와 평균 FPS 또는 프레임 시간 측정값을 기록하고, 관통·떨림·과도한 신축 중 최소 3개 품질 항목의 수정 전후를 표로 남긴다.
- **사전 조사 반영:** JD 12의 갭과 보완 행동에만 사용했다. Epic 자료가 Chaos solver와 cloth painting 워크플로, 그리고 프로덕션에서 효율성과 시각적 충실도를 함께 다루는 맥락을 제시하므로, 이력서에 없는 Chaos Cloth·painting·성능 검증을 갭으로 명시하고 결과물에 품질과 FPS/프레임 시간 비교를 포함하도록 했다. 이 자료는 지원자 경험의 증거로 사용하지 않았다.
- **예상 질문:** Vellum과 nCloth로 완료한 의상·헤어 시뮬레이션 샷 120여 개에서, 품질 문제를 발견하고 설정 또는 에셋을 조정해 해결한 사례를 하나 설명해 주세요.
  - 답변 방향: “Houdini Vellum과 Maya nCloth로 의상과 헤어 시뮬레이션 샷 120여 개 완료”라는 사실을 중심으로 실제 수행한 범위만 설명한다. 이력서에 없는 특정 문제·설정값·성과는 만들어 내지 않는다.
- **예상 질문:** 오프라인 VFX용 Vellum/nCloth 경험을 Chaos Cloth의 실시간 cloth painting과 성능 예산 환경으로 옮길 때, 무엇을 새로 검증해야 합니까?
  - 답변 방향: 이력서에 Chaos Cloth 실무 경험은 없음을 밝힌다. 오프라인 결과물 중심의 Vellum/nCloth 경험과 달리, UE5 포트폴리오에서 cloth painting·충돌 설정·프레임 시간 또는 FPS·시각 품질을 함께 비교 검증하겠다고 답한다.
- **참고:** <https://dev.epicgames.com/community/learning/tutorials/MZeq/unreal-engine-fortnite-chaos-cloth-demystified-a-zero-to-hero-guide-to-chaos-cloth>, <https://dev.epicgames.com/community/learning/tutorials/OPM3/unreal-engine-chaos-cloth-tool-overview>

### C++ 또는 Blueprint로 엔진 툴을 제작한 경험 (전환 가능)

- **이어지는 경험:** Unreal Engine 5 안에서 Control Rig와 걷기·달리기 State Machine을 구성한 개인 프로젝트가 있어, 엔진 에디터 내 애니메이션 관련 자산을 만들고 검증하는 출발점은 있다. VFX 업무의 PyMEL·OpenMaya 및 Maya Python 자동화 경험은 툴의 사용자 작업을 줄이는 문제 해결 경험으로 이어질 수 있다. 다만 이는 오프라인 DCC(Maya)용 툴 경험이며, 실시간 엔진에서 C++ 또는 Blueprint로 제작·배포한 엔진 툴 경험과는 구분해야 한다.
- **보완 행동:** 4주 안에 Blueprint 기반 Editor Utility Widget 1개를 제작해 UE5 프로젝트에 배포한다. 애니메이터가 선택한 Skeletal Mesh/Animation Sequence의 누락 소켓·에셋 네이밍·필수 애님 커브를 일괄 검사하고 결과를 CSV로 내보내게 하며, 테스트 에셋 30개에서 검사 결과 30건을 기록한다. README 1개, 3분 데모 영상 1개, 사용 전후 수동 점검 시간(에셋당 초) 비교표 1개를 남긴다.
- **예상 질문:** UE5 개인 프로젝트에서 Control Rig와 걷기·달리기 State Machine을 어떤 목적과 방식으로 구성했고, 본인이 직접 구현한 범위는 어디까지입니까?
  - 답변 방향: 이력서의 “Unreal Engine 5에서 Control Rig로 이족 보행 캐릭터의 컨트롤을 만들고 간단한 걷기·달리기 State Machine 구성 (개인 학습, 2개월)”을 바탕으로, 개인 학습 프로젝트였다는 범위 안에서 컨트롤 제작과 상태 구성 과정을 설명한다.
- **예상 질문:** C++ 또는 Blueprint로 다른 팀원이 쓰는 엔진 툴을 제작하고 배포·개선한 사례가 있습니까? 없다면 Maya 스크립트 경험과 어떻게 구분하며 무엇을 보완하겠습니까?
  - 답변 방향: 이력서에는 해당 직접 사례가 없음을 분명히 하고, PyMEL·OpenMaya 모듈형 오토 리깅 툴 및 Maya Python 검수 스크립트는 Maya 환경의 자동화 경험이라고 구분한다. 이후 Blueprint 기반 UE 에디터 툴 결과물로 보완하겠다는 계획만 설명한다.

### 아티스트 대상 툴 문서화와 교육 경험 (충족)

- **보완 행동:** 지원 전 2주 안에 기존 툴 사용 문서를 바탕으로 공개 가능한 익명화 포트폴리오 1건을 만든다. 설치·기능·오류 해결·FAQ를 포함한 8페이지 이상 사용자 가이드와 30분 교육용 슬라이드 10장 이상을 제작하고, 동료 또는 지인 3명에게 따라 하게 해 완료율 100%와 발견된 개선 항목 5개 이상을 기록한다.
- **예상 질문:** 애니메이터 20명을 대상으로 진행한 분기별 교육에서, 어떤 리깅 툴 기능을 어떤 순서와 방식으로 설명했고 교육 후 사용자 지원은 어떻게 했습니까?
  - 답변 방향: 이력서에 있는 '사내 리깅 툴 사용 문서' 작성과 '애니메이터 20명을 대상으로 분기별 교육 진행' 사실을 중심으로, 실제 기억하는 교육 대상·주기·담당 범위만 구체적으로 설명한다.
- **예상 질문:** 문서의 구성, 온보딩 적용 방식, 교육 효과를 수치로 증명할 수 있습니까? 실시간 엔진용 애니메이션 툴 문서화와는 무엇이 달라질까요?
  - 답변 방향: 이력서에는 문서 형식·효과 수치나 Unreal 기반 교육 경험이 없으므로 추정해 답하지 않는다. VFX의 오프라인 렌더 중심 리깅 툴 문서·교육 경험까지를 사실로 밝히고, 게임 실시간 엔진 환경의 문서화는 보완 포트폴리오로 검증하겠다고 답한다.