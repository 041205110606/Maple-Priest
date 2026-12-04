"""메이플스토리 API 엔드포인트 목록.

이 파일은 tools/nexon_spec 으로 자동 생성되었습니다. 직접 고치지 말고 생성기를 다시 실행하세요.
사용 예:
    from maple_priest.nexon import endpoints
    basic = await bot.nexon.get(endpoints.CHARACTER_BASIC, api_key, ocid=ocid)
    # basic 은 schemas.character.CharacterBasic

각 엔드포인트의 파라미터·응답 필드 설명: docs/nexon-openapi/maplestory/
"""

from .schemas import character, union, guild, history, battle_practice, ranking, scheduler, notice
from .spec import Endpoint, Param

# ── 캐릭터 정보 조회 (character) ──────────────────────────────────────────
CHARACTER_LIST: Endpoint[character.CharacterList] = Endpoint(
    name='CHARACTER_LIST',
    path='/maplestory/v1/character/list',
    category='character',
    summary='캐릭터 목록 조회',
    model=character.CharacterList,
    params=(
    ),
)

USER_ACHIEVEMENT: Endpoint[character.Achievement] = Endpoint(
    name='USER_ACHIEVEMENT',
    path='/maplestory/v1/user/achievement',
    category='character',
    summary='업적 정보 조회',
    model=character.Achievement,
    params=(
    ),
)

ID: Endpoint[character.Character] = Endpoint(
    name='ID',
    path='/maplestory/v1/id',
    category='character',
    summary='캐릭터 식별자(ocid) 조회',
    model=character.Character,
    params=(
        Param('character_name', 'character_name', 'query', True, '캐릭터 명'),
    ),
)

CHARACTER_BASIC: Endpoint[character.CharacterBasic] = Endpoint(
    name='CHARACTER_BASIC',
    path='/maplestory/v1/character/basic',
    category='character',
    summary='기본 정보 조회',
    model=character.CharacterBasic,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_POPULARITY: Endpoint[character.CharacterPopularity] = Endpoint(
    name='CHARACTER_POPULARITY',
    path='/maplestory/v1/character/popularity',
    category='character',
    summary='인기도 정보 조회',
    model=character.CharacterPopularity,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_STAT: Endpoint[character.CharacterStat] = Endpoint(
    name='CHARACTER_STAT',
    path='/maplestory/v1/character/stat',
    category='character',
    summary='종합 능력치 정보 조회',
    model=character.CharacterStat,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_HYPER_STAT: Endpoint[character.CharacterHyperStat] = Endpoint(
    name='CHARACTER_HYPER_STAT',
    path='/maplestory/v1/character/hyper-stat',
    category='character',
    summary='하이퍼스탯 정보 조회',
    model=character.CharacterHyperStat,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_PROPENSITY: Endpoint[character.CharacterPropensity] = Endpoint(
    name='CHARACTER_PROPENSITY',
    path='/maplestory/v1/character/propensity',
    category='character',
    summary='성향 정보 조회',
    model=character.CharacterPropensity,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_ABILITY: Endpoint[character.CharacterAbility] = Endpoint(
    name='CHARACTER_ABILITY',
    path='/maplestory/v1/character/ability',
    category='character',
    summary='어빌리티 정보 조회',
    model=character.CharacterAbility,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_ITEM_EQUIPMENT: Endpoint[character.CharacterItemEquipment] = Endpoint(
    name='CHARACTER_ITEM_EQUIPMENT',
    path='/maplestory/v1/character/item-equipment',
    category='character',
    summary='장착 장비 정보 조회 (캐시 장비 제외)',
    model=character.CharacterItemEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_CASHITEM_EQUIPMENT: Endpoint[character.CharacterCashItemEquipment] = Endpoint(
    name='CHARACTER_CASHITEM_EQUIPMENT',
    path='/maplestory/v1/character/cashitem-equipment',
    category='character',
    summary='장착 캐시 장비 정보 조회',
    model=character.CharacterCashItemEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_SYMBOL_EQUIPMENT: Endpoint[character.CharacterSymbolEquipment] = Endpoint(
    name='CHARACTER_SYMBOL_EQUIPMENT',
    path='/maplestory/v1/character/symbol-equipment',
    category='character',
    summary='장착 심볼 정보 조회',
    model=character.CharacterSymbolEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_SET_EFFECT: Endpoint[character.CharacterSetEffect] = Endpoint(
    name='CHARACTER_SET_EFFECT',
    path='/maplestory/v1/character/set-effect',
    category='character',
    summary='적용 세트 효과 정보 조회',
    model=character.CharacterSetEffect,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_BEAUTY_EQUIPMENT: Endpoint[character.CharacterBeautyEquipment] = Endpoint(
    name='CHARACTER_BEAUTY_EQUIPMENT',
    path='/maplestory/v1/character/beauty-equipment',
    category='character',
    summary='장착 헤어, 성형, 피부 정보 조회',
    model=character.CharacterBeautyEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_ANDROID_EQUIPMENT: Endpoint[character.CharacterAndroidEquipment] = Endpoint(
    name='CHARACTER_ANDROID_EQUIPMENT',
    path='/maplestory/v1/character/android-equipment',
    category='character',
    summary='장착 안드로이드 정보 조회',
    model=character.CharacterAndroidEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_PET_EQUIPMENT: Endpoint[character.CharacterPetEquipment] = Endpoint(
    name='CHARACTER_PET_EQUIPMENT',
    path='/maplestory/v1/character/pet-equipment',
    category='character',
    summary='장착 펫 정보 조회',
    model=character.CharacterPetEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_SKILL: Endpoint[character.CharacterSkill] = Endpoint(
    name='CHARACTER_SKILL',
    path='/maplestory/v1/character/skill',
    category='character',
    summary='스킬 정보 조회',
    model=character.CharacterSkill,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
        Param('character_skill_grade', 'character_skill_grade', 'query', True, '조회하고자 하는 전직 차수\n- 0: 0차 스킬 및 제로 공용스킬\n- 1: 1차 스킬\n- 1.5: 1.5차 스킬\n- 2: 2차 스킬\n- 2.5: 2.5차 스킬\n- 3: 3차 스킬\n- 4: 4차 스킬 및 제로 알파/베타 스킬\n- hyperpassive: 하이퍼 패시브 스킬\n- hyperactive: 하이퍼 액티브 스킬\n- 5: 5차 스킬\n- 6: 6차 스킬', enum=('0', '1', '1.5', '2', '2.5', '3', '4', 'hyperpassive', 'hyperactive', '5', '6')),
    ),
)

CHARACTER_LINK_SKILL: Endpoint[character.CharacterLinkSkill] = Endpoint(
    name='CHARACTER_LINK_SKILL',
    path='/maplestory/v1/character/link-skill',
    category='character',
    summary='장착 링크 스킬 정보 조회',
    model=character.CharacterLinkSkill,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_VMATRIX: Endpoint[character.CharacterVMatrix] = Endpoint(
    name='CHARACTER_VMATRIX',
    path='/maplestory/v1/character/vmatrix',
    category='character',
    summary='V매트릭스 정보 조회',
    model=character.CharacterVMatrix,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_HEXAMATRIX: Endpoint[character.CharacterHexaMatrix] = Endpoint(
    name='CHARACTER_HEXAMATRIX',
    path='/maplestory/v1/character/hexamatrix',
    category='character',
    summary='HEXA 코어 정보 조회',
    model=character.CharacterHexaMatrix,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_HEXAMATRIX_STAT: Endpoint[character.CharacterHexaMatrixStat] = Endpoint(
    name='CHARACTER_HEXAMATRIX_STAT',
    path='/maplestory/v1/character/hexamatrix-stat',
    category='character',
    summary='HEXA 매트릭스 설정 HEXA 스탯 정보 조회',
    model=character.CharacterHexaMatrixStat,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_DOJANG: Endpoint[character.CharacterDojang] = Endpoint(
    name='CHARACTER_DOJANG',
    path='/maplestory/v1/character/dojang',
    category='character',
    summary='무릉도장 최고 기록 정보 조회',
    model=character.CharacterDojang,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_OTHER_STAT: Endpoint[character.CharacterOtherStat] = Endpoint(
    name='CHARACTER_OTHER_STAT',
    path='/maplestory/v1/character/other-stat',
    category='character',
    summary='기타 능력치 영향 요소 정보 조회',
    model=character.CharacterOtherStat,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT: Endpoint[character.RingExchangeSkillEquipment] = Endpoint(
    name='CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT',
    path='/maplestory/v1/character/ring-exchange-skill-equipment',
    category='character',
    summary='링 익스체인지 스킬 등록 장비 조회',
    model=character.RingExchangeSkillEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

CHARACTER_RING_RESERVE_SKILL_EQUIPMENT: Endpoint[character.RingReserveSkillEquipment] = Endpoint(
    name='CHARACTER_RING_RESERVE_SKILL_EQUIPMENT',
    path='/maplestory/v1/character/ring-reserve-skill-equipment',
    category='character',
    summary='예비 특수 반지 장착 정보 조회',
    model=character.RingReserveSkillEquipment,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

# ── 유니온 정보 조회 (union) ──────────────────────────────────────────────
USER_UNION: Endpoint[union.Union] = Endpoint(
    name='USER_UNION',
    path='/maplestory/v1/user/union',
    category='union',
    summary='유니온 정보 조회',
    model=union.Union,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

USER_UNION_RAIDER: Endpoint[union.UnionRaider] = Endpoint(
    name='USER_UNION_RAIDER',
    path='/maplestory/v1/user/union-raider',
    category='union',
    summary='유니온 공격대 정보 조회',
    model=union.UnionRaider,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

USER_UNION_ARTIFACT: Endpoint[union.UnionArtifact] = Endpoint(
    name='USER_UNION_ARTIFACT',
    path='/maplestory/v1/user/union-artifact',
    category='union',
    summary='유니온 아티팩트 정보 조회',
    model=union.UnionArtifact,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

USER_UNION_CHAMPION: Endpoint[union.UnionChampion] = Endpoint(
    name='USER_UNION_CHAMPION',
    path='/maplestory/v1/user/union-champion',
    category='union',
    summary='유니온 챔피언 정보 조회',
    model=union.UnionChampion,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

# ── 길드 정보 조회 (guild) ───────────────────────────────────────────────
GUILD_ID: Endpoint[guild.Guild] = Endpoint(
    name='GUILD_ID',
    path='/maplestory/v1/guild/id',
    category='guild',
    summary='길드 식별자(oguild_id) 정보 조회',
    model=guild.Guild,
    params=(
        Param('guild_name', 'guild_name', 'query', True, '길드 명'),
        Param('world_name', 'world_name', 'query', True, '월드 명\n- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 헬리오스로 갱신 부탁드립니다.', enum=('스카니아', '베라', '루나', '제니스', '크로아', '유니온', '엘리시움', '이노시스', '레드', '오로라', '아케인', '노바', '에오스', '핼리오스', '챌린저스', '챌린저스2', '챌린저스3', '챌린저스4')),
    ),
)

GUILD_BASIC: Endpoint[guild.GuildBasic] = Endpoint(
    name='GUILD_BASIC',
    path='/maplestory/v1/guild/basic',
    category='guild',
    summary='기본 정보 조회',
    model=guild.GuildBasic,
    params=(
        Param('oguild_id', 'oguild_id', 'query', True, '길드 식별자'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST, YYYY-MM-DD)'),
    ),
)

# ── 확률 정보 조회 (history) ─────────────────────────────────────────────
LEGACY_OUID: Endpoint[history.User] = Endpoint(
    name='LEGACY_OUID',
    path='/maplestory/legacy/ouid',
    category='history',
    summary='계정 식별자(ouid) 조회 (구 API KEY 사용)',
    model=history.User,
    params=(
        Param('x-nxopen-legacy-api-key', 'x_nxopen_legacy_api_key', 'header', True, '구 개발자센터 API KEY'),
    ),
    uses_api_key=False,
)

OUID: Endpoint[history.User] = Endpoint(
    name='OUID',
    path='/maplestory/v1/ouid',
    category='history',
    summary='계정 식별자(ouid) 조회',
    model=history.User,
    params=(
    ),
)

HISTORY_STARFORCE: Endpoint[history.StarforceHistory] = Endpoint(
    name='HISTORY_STARFORCE',
    path='/maplestory/v1/history/starforce',
    category='history',
    summary='스타포스 강화 결과 조회',
    model=history.StarforceHistory,
    params=(
        Param('count', 'count', 'query', True, '한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
        Param('cursor', 'cursor', 'query', False, '페이징 처리를 위한 cursor. <br> 응답 값으로 받은 next_cursor를 사용하여 다음 데이터 리스트를 조회합니다. <br> (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
    ),
)

HISTORY_POTENTIAL: Endpoint[history.PotentialHistory] = Endpoint(
    name='HISTORY_POTENTIAL',
    path='/maplestory/v1/history/potential',
    category='history',
    summary='잠재능력 재설정 이용 결과 조회',
    model=history.PotentialHistory,
    params=(
        Param('count', 'count', 'query', True, '한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)<br>* 옵션 재설정을 3회 진행한 결과가 포함될 경우 입력한 count보다 적은 수로 조회될 수 있습니다.'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
        Param('cursor', 'cursor', 'query', False, '페이징 처리를 위한 cursor (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
    ),
)

HISTORY_CUBE: Endpoint[history.CubeHistory] = Endpoint(
    name='HISTORY_CUBE',
    path='/maplestory/v1/history/cube',
    category='history',
    summary='큐브 및 특수 재화 사용 결과 조회',
    model=history.CubeHistory,
    params=(
        Param('count', 'count', 'query', True, '한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)<br>* 옵션 재설정을 3회 진행한 결과가 포함될 경우 입력한 count보다 적은 수로 조회될 수 있습니다.'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
        Param('cursor', 'cursor', 'query', False, '페이징 처리를 위한 cursor (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
    ),
)

HISTORY_SOUL_POTENTIAL: Endpoint[history.SoulPotentialHistory] = Endpoint(
    name='HISTORY_SOUL_POTENTIAL',
    path='/maplestory/v1/history/soul-potential',
    category='history',
    summary='소울 잠재능력 재설정 이용 결과 조회',
    model=history.SoulPotentialHistory,
    params=(
        Param('count', 'count', 'query', True, '한번에 가져오려는 결과의 갯수(최소 10, 최대 1000)<br>* 옵션 재설정을 3회 진행한 결과가 포함될 경우 입력한 count보다 적은 수로 조회될 수 있습니다.'),
        Param('date', 'date', 'query', False, '조회 기준일 (KST) (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
        Param('cursor', 'cursor', 'query', False, '페이징 처리를 위한 cursor (date와 cursor 파라미터 중 1개 이상은 필수 입력)'),
    ),
)

# ── 연무장 정보 조회 (battle_practice) ────────────────────────────────────
BATTLE_PRACTICE_REPLAY_ID: Endpoint[battle_practice.ReplayId] = Endpoint(
    name='BATTLE_PRACTICE_REPLAY_ID',
    path='/maplestory/v1/battle-practice/replay-id',
    category='battle_practice',
    summary='연무장 리플레이 식별자 조회',
    model=battle_practice.ReplayId,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자'),
    ),
)

BATTLE_PRACTICE_RESULT: Endpoint[battle_practice.BattlePracticeResult] = Endpoint(
    name='BATTLE_PRACTICE_RESULT',
    path='/maplestory/v1/battle-practice/result',
    category='battle_practice',
    summary='연무장 측정 결과 정보 조회',
    model=battle_practice.BattlePracticeResult,
    params=(
        Param('replay_id', 'replay_id', 'query', True, '연무장 리플레이 고유 식별자'),
    ),
)

BATTLE_PRACTICE_SKILL_TIMELINE: Endpoint[battle_practice.SkillTimeline] = Endpoint(
    name='BATTLE_PRACTICE_SKILL_TIMELINE',
    path='/maplestory/v1/battle-practice/skill-timeline',
    category='battle_practice',
    summary='연무장 스킬 사용 내역 조회',
    model=battle_practice.SkillTimeline,
    params=(
        Param('replay_id', 'replay_id', 'query', True, '연무장 리플레이 고유 식별자'),
        Param('page_no', 'page_no', 'query', False, '페이지 번호 (미입력 시 1페이지 조회)'),
    ),
)

BATTLE_PRACTICE_CHARACTER_INFO: Endpoint[battle_practice.BattlePracticeCharacterInfo] = Endpoint(
    name='BATTLE_PRACTICE_CHARACTER_INFO',
    path='/maplestory/v1/battle-practice/character-info',
    category='battle_practice',
    summary='연무장 입장 시 캐릭터 능력치 관련 정보 조회',
    model=battle_practice.BattlePracticeCharacterInfo,
    params=(
        Param('replay_id', 'replay_id', 'query', True, '연무장 리플레이 고유 식별자'),
    ),
)

# ── 랭킹 정보 조회 (ranking) ─────────────────────────────────────────────
RANKING_OVERALL: Endpoint[ranking.OverallRanking] = Endpoint(
    name='RANKING_OVERALL',
    path='/maplestory/v1/ranking/overall',
    category='ranking',
    summary='종합 랭킹 정보 조회',
    model=ranking.OverallRanking,
    params=(
        Param('date', 'date', 'query', True, '조회 기준일 (KST)'),
        Param('world_name', 'world_name', 'query', False, '월드 명\n- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.', enum=('스카니아', '베라', '루나', '제니스', '크로아', '유니온', '엘리시움', '이노시스', '레드', '오로라', '아케인', '노바', '에오스', '핼리오스', '챌린저스', '챌린저스2', '챌린저스3', '챌린저스4')),
        Param('world_type', 'world_type', 'query', False, '월드 타입 (0:일반, 1:에오스,핼리오스) (기본 값은 0이며, world_name 입력 시 미 반영)'),
        Param('class', 'class_', 'query', False, '직업 및 전직', enum=('초보자-전체 전직', '전사-전체 전직', '전사-검사', '전사-파이터', '전사-페이지', '전사-스피어맨', '전사-크루세이더', '전사-나이트', '전사-버서커', '전사-히어로', '전사-팔라딘', '전사-다크나이트', '마법사-전체 전직', '마법사-매지션', '마법사-위자드(불,독)', '마법사-위자드(썬,콜)', '마법사-클레릭', '마법사-메이지(불,독)', '마법사-메이지(썬,콜)', '마법사-프리스트', '마법사-아크메이지(불,독)', '마법사-아크메이지(썬,콜)', '마법사-비숍', '궁수-전체 전직', '궁수-아처', '궁수-헌터', '궁수-사수', '궁수-레인저', '궁수-저격수', '궁수-보우마스터', '궁수-신궁', '궁수-아처(패스파인더)', '궁수-에인션트아처', '궁수-체이서', '궁수-패스파인더', '도적-전체 전직', '도적-로그', '도적-어쌔신', '도적-시프', '도적-허밋', '도적-시프마스터', '도적-나이트로드', '도적-섀도어', '도적-세미듀어러', '도적-듀어러', '도적-듀얼마스터', '도적-슬래셔', '도적-듀얼블레이더', '해적-전체 전직', '해적-해적', '해적-인파이터', '해적-건슬링거', '해적-캐논슈터', '해적-버커니어', '해적-발키리', '해적-캐논블래스터', '해적-바이퍼', '해적-캡틴', '해적-캐논마스터', '기사단-전체 전직', '기사단-노블레스', '기사단-소울마스터', '기사단-플레임위자드', '기사단-윈드브레이커', '기사단-나이트워커', '기사단-스트라이커', '기사단-미하일', '아란-전체 전직', '에반-전체 전직', '레지스탕스-전체 전직', '레지스탕스-시티즌', '레지스탕스-배틀메이지', '레지스탕스-와일드헌터', '레지스탕스-메카닉', '레지스탕스-데몬슬레이어', '레지스탕스-데몬어벤져', '레지스탕스-제논', '레지스탕스-블래스터', '메르세데스-전체 전직', '팬텀-전체 전직', '루미너스-전체 전직', '카이저-전체 전직', '엔젤릭버스터-전체 전직', '초월자-전체 전직', '초월자-제로', '은월-전체 전직', '프렌즈 월드-전체 전직', '프렌즈 월드-키네시스', '카데나-전체 전직', '일리움-전체 전직', '아크-전체 전직', '호영-전체 전직', '아델-전체 전직', '카인-전체 전직', '라라-전체 전직', '칼리-전체 전직', '렌-전체 전직', '레테-전체 전직')),
        Param('ocid', 'ocid', 'query', False, '캐릭터 식별자'),
        Param('page', 'page', 'query', False, '페이지 번호'),
    ),
)

RANKING_UNION: Endpoint[ranking.UnionRanking] = Endpoint(
    name='RANKING_UNION',
    path='/maplestory/v1/ranking/union',
    category='ranking',
    summary='유니온 랭킹 정보 조회',
    model=ranking.UnionRanking,
    params=(
        Param('date', 'date', 'query', True, '조회 기준일 (KST)'),
        Param('world_name', 'world_name', 'query', False, '월드 명\n- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.', enum=('스카니아', '베라', '루나', '제니스', '크로아', '유니온', '엘리시움', '이노시스', '레드', '오로라', '아케인', '노바', '에오스', '핼리오스')),
        Param('ocid', 'ocid', 'query', False, '캐릭터 식별자'),
        Param('page', 'page', 'query', False, '페이지 번호'),
    ),
)

RANKING_GUILD: Endpoint[ranking.GuildRanking] = Endpoint(
    name='RANKING_GUILD',
    path='/maplestory/v1/ranking/guild',
    category='ranking',
    summary='길드 랭킹 정보 조회',
    model=ranking.GuildRanking,
    params=(
        Param('date', 'date', 'query', True, '조회 기준일 (KST)'),
        Param('world_name', 'world_name', 'query', False, '월드 명\n- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.', enum=('스카니아', '베라', '루나', '제니스', '크로아', '유니온', '엘리시움', '이노시스', '레드', '오로라', '아케인', '노바', '에오스', '핼리오스', '챌린저스', '챌린저스2', '챌린저스3', '챌린저스4')),
        Param('ranking_type', 'ranking_type', 'query', True, '랭킹 타입 (0:주간 명성치, 1:플래그 레이스, 2:지하 수로)'),
        Param('guild_name', 'guild_name', 'query', False, '길드 명'),
        Param('page', 'page', 'query', False, '페이지 번호'),
    ),
)

RANKING_DOJANG: Endpoint[ranking.DojangRanking] = Endpoint(
    name='RANKING_DOJANG',
    path='/maplestory/v1/ranking/dojang',
    category='ranking',
    summary='무릉도장 랭킹 정보 조회',
    model=ranking.DojangRanking,
    params=(
        Param('date', 'date', 'query', True, '조회 기준일 (KST)'),
        Param('world_name', 'world_name', 'query', False, '월드 명\n- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.', enum=('스카니아', '베라', '루나', '제니스', '크로아', '유니온', '엘리시움', '이노시스', '레드', '오로라', '아케인', '노바', '에오스', '핼리오스', '챌린저스', '챌린저스2', '챌린저스3', '챌린저스4')),
        Param('difficulty', 'difficulty', 'query', True, '구간 (0:일반, 1:통달)'),
        Param('class', 'class_', 'query', False, '직업 및 전직', enum=('초보자-전체 전직', '전사-전체 전직', '전사-검사', '전사-파이터', '전사-페이지', '전사-스피어맨', '전사-크루세이더', '전사-나이트', '전사-버서커', '전사-히어로', '전사-팔라딘', '전사-다크나이트', '마법사-전체 전직', '마법사-매지션', '마법사-위자드(불,독)', '마법사-위자드(썬,콜)', '마법사-클레릭', '마법사-메이지(불,독)', '마법사-메이지(썬,콜)', '마법사-프리스트', '마법사-아크메이지(불,독)', '마법사-아크메이지(썬,콜)', '마법사-비숍', '궁수-전체 전직', '궁수-아처', '궁수-헌터', '궁수-사수', '궁수-레인저', '궁수-저격수', '궁수-보우마스터', '궁수-신궁', '궁수-아처(패스파인더)', '궁수-에인션트아처', '궁수-체이서', '궁수-패스파인더', '도적-전체 전직', '도적-로그', '도적-어쌔신', '도적-시프', '도적-허밋', '도적-시프마스터', '도적-나이트로드', '도적-섀도어', '도적-세미듀어러', '도적-듀어러', '도적-듀얼마스터', '도적-슬래셔', '도적-듀얼블레이더', '해적-전체 전직', '해적-해적', '해적-인파이터', '해적-건슬링거', '해적-캐논슈터', '해적-버커니어', '해적-발키리', '해적-캐논블래스터', '해적-바이퍼', '해적-캡틴', '해적-캐논마스터', '기사단-전체 전직', '기사단-노블레스', '기사단-소울마스터', '기사단-플레임위자드', '기사단-윈드브레이커', '기사단-나이트워커', '기사단-스트라이커', '기사단-미하일', '아란-전체 전직', '에반-전체 전직', '레지스탕스-전체 전직', '레지스탕스-시티즌', '레지스탕스-배틀메이지', '레지스탕스-와일드헌터', '레지스탕스-메카닉', '레지스탕스-데몬슬레이어', '레지스탕스-데몬어벤져', '레지스탕스-제논', '레지스탕스-블래스터', '메르세데스-전체 전직', '팬텀-전체 전직', '루미너스-전체 전직', '카이저-전체 전직', '엔젤릭버스터-전체 전직', '초월자-전체 전직', '초월자-제로', '은월-전체 전직', '프렌즈 월드-전체 전직', '프렌즈 월드-키네시스', '카데나-전체 전직', '일리움-전체 전직', '아크-전체 전직', '호영-전체 전직', '아델-전체 전직', '카인-전체 전직', '라라-전체 전직', '칼리-전체 전직', '렌-전체 전직', '레테-전체 전직')),
        Param('ocid', 'ocid', 'query', False, '캐릭터 식별자'),
        Param('page', 'page', 'query', False, '페이지 번호'),
    ),
)

RANKING_THESEED: Endpoint[ranking.TheSeedRanking] = Endpoint(
    name='RANKING_THESEED',
    path='/maplestory/v1/ranking/theseed',
    category='ranking',
    summary='더 시드 랭킹 정보 조회',
    model=ranking.TheSeedRanking,
    params=(
        Param('date', 'date', 'query', True, '조회 기준일 (KST)'),
        Param('world_name', 'world_name', 'query', False, '월드 명\n- 2024년 12월 19일 이후 30일간 리부트, 리부트2 입력 시 에오스, 핼리오스로 연결됩니다.<br>리부트, 리부트2로 조회하시던 부분은 30일 이내 에오스, 핼리오스로 갱신 부탁드립니다.', enum=('스카니아', '베라', '루나', '제니스', '크로아', '유니온', '엘리시움', '이노시스', '레드', '오로라', '아케인', '노바', '에오스', '핼리오스', '챌린저스', '챌린저스2', '챌린저스3', '챌린저스4')),
        Param('ocid', 'ocid', 'query', False, '캐릭터 식별자'),
        Param('page', 'page', 'query', False, '페이지 번호'),
    ),
)

RANKING_ACHIEVEMENT: Endpoint[ranking.AchievementRanking] = Endpoint(
    name='RANKING_ACHIEVEMENT',
    path='/maplestory/v1/ranking/achievement',
    category='ranking',
    summary='업적 랭킹 정보 조회',
    model=ranking.AchievementRanking,
    params=(
        Param('date', 'date', 'query', True, '조회 기준일 (KST)'),
        Param('ocid', 'ocid', 'query', False, '캐릭터 식별자'),
        Param('page', 'page', 'query', False, '페이지 번호'),
    ),
)

# ── 스케줄러 정보 조회 (scheduler) ─────────────────────────────────────────
SCHEDULER_CHARACTER_STATE: Endpoint[scheduler.CharacterStateResponse] = Endpoint(
    name='SCHEDULER_CHARACTER_STATE',
    path='/maplestory/v1/scheduler/character-state',
    category='scheduler',
    summary='캐릭터의 스케줄러 정보 조회',
    model=scheduler.CharacterStateResponse,
    params=(
        Param('ocid', 'ocid', 'query', True, '캐릭터 식별자<br> 자신의 계정에 속한 캐릭터만 조회가 가능합니다.'),
        Param('date', 'date', 'query', False, '조회 기준일 (YYYY-MM-DD), 미입력 시 오늘 날짜<br>캐릭터가 해당 기준일에 접속하지 않은 경우, 응답 결과가 없을 수 있음'),
    ),
)

# ── 공지 정보 조회 (notice) ──────────────────────────────────────────────
NOTICE: Endpoint[notice.NoticeList] = Endpoint(
    name='NOTICE',
    path='/maplestory/v1/notice',
    category='notice',
    summary='공지사항 목록 조회',
    model=notice.NoticeList,
    params=(
    ),
)

NOTICE_DETAIL: Endpoint[notice.NoticeDetail] = Endpoint(
    name='NOTICE_DETAIL',
    path='/maplestory/v1/notice/detail',
    category='notice',
    summary='공지사항 상세 조회',
    model=notice.NoticeDetail,
    params=(
        Param('notice_id', 'notice_id', 'query', True, '공지 식별자'),
    ),
)

NOTICE_UPDATE: Endpoint[notice.UpdateNoticeList] = Endpoint(
    name='NOTICE_UPDATE',
    path='/maplestory/v1/notice-update',
    category='notice',
    summary='업데이트 목록 조회',
    model=notice.UpdateNoticeList,
    params=(
    ),
)

NOTICE_UPDATE_DETAIL: Endpoint[notice.UpdateNoticeDetail] = Endpoint(
    name='NOTICE_UPDATE_DETAIL',
    path='/maplestory/v1/notice-update/detail',
    category='notice',
    summary='업데이트 상세 조회',
    model=notice.UpdateNoticeDetail,
    params=(
        Param('notice_id', 'notice_id', 'query', True, '공지 식별자'),
    ),
)

NOTICE_EVENT: Endpoint[notice.EventNoticeList] = Endpoint(
    name='NOTICE_EVENT',
    path='/maplestory/v1/notice-event',
    category='notice',
    summary='진행 중 이벤트 목록 조회',
    model=notice.EventNoticeList,
    params=(
    ),
)

NOTICE_EVENT_DETAIL: Endpoint[notice.EventNoticeDetail] = Endpoint(
    name='NOTICE_EVENT_DETAIL',
    path='/maplestory/v1/notice-event/detail',
    category='notice',
    summary='진행 중 이벤트 상세 조회',
    model=notice.EventNoticeDetail,
    params=(
        Param('notice_id', 'notice_id', 'query', True, '공지 식별자'),
    ),
)

NOTICE_CASHSHOP: Endpoint[notice.CashshopNoticeList] = Endpoint(
    name='NOTICE_CASHSHOP',
    path='/maplestory/v1/notice-cashshop',
    category='notice',
    summary='캐시샵 공지 목록 조회',
    model=notice.CashshopNoticeList,
    params=(
    ),
)

NOTICE_CASHSHOP_DETAIL: Endpoint[notice.CashshopNoticeDetail] = Endpoint(
    name='NOTICE_CASHSHOP_DETAIL',
    path='/maplestory/v1/notice-cashshop/detail',
    category='notice',
    summary='캐시샵 공지 상세 조회',
    model=notice.CashshopNoticeDetail,
    params=(
        Param('notice_id', 'notice_id', 'query', True, '공지 식별자'),
    ),
)

ALL: tuple[Endpoint, ...] = (
    CHARACTER_LIST,
    USER_ACHIEVEMENT,
    ID,
    CHARACTER_BASIC,
    CHARACTER_POPULARITY,
    CHARACTER_STAT,
    CHARACTER_HYPER_STAT,
    CHARACTER_PROPENSITY,
    CHARACTER_ABILITY,
    CHARACTER_ITEM_EQUIPMENT,
    CHARACTER_CASHITEM_EQUIPMENT,
    CHARACTER_SYMBOL_EQUIPMENT,
    CHARACTER_SET_EFFECT,
    CHARACTER_BEAUTY_EQUIPMENT,
    CHARACTER_ANDROID_EQUIPMENT,
    CHARACTER_PET_EQUIPMENT,
    CHARACTER_SKILL,
    CHARACTER_LINK_SKILL,
    CHARACTER_VMATRIX,
    CHARACTER_HEXAMATRIX,
    CHARACTER_HEXAMATRIX_STAT,
    CHARACTER_DOJANG,
    CHARACTER_OTHER_STAT,
    CHARACTER_RING_EXCHANGE_SKILL_EQUIPMENT,
    CHARACTER_RING_RESERVE_SKILL_EQUIPMENT,
    USER_UNION,
    USER_UNION_RAIDER,
    USER_UNION_ARTIFACT,
    USER_UNION_CHAMPION,
    GUILD_ID,
    GUILD_BASIC,
    LEGACY_OUID,
    OUID,
    HISTORY_STARFORCE,
    HISTORY_POTENTIAL,
    HISTORY_CUBE,
    HISTORY_SOUL_POTENTIAL,
    BATTLE_PRACTICE_REPLAY_ID,
    BATTLE_PRACTICE_RESULT,
    BATTLE_PRACTICE_SKILL_TIMELINE,
    BATTLE_PRACTICE_CHARACTER_INFO,
    RANKING_OVERALL,
    RANKING_UNION,
    RANKING_GUILD,
    RANKING_DOJANG,
    RANKING_THESEED,
    RANKING_ACHIEVEMENT,
    SCHEDULER_CHARACTER_STATE,
    NOTICE,
    NOTICE_DETAIL,
    NOTICE_UPDATE,
    NOTICE_UPDATE_DETAIL,
    NOTICE_EVENT,
    NOTICE_EVENT_DETAIL,
    NOTICE_CASHSHOP,
    NOTICE_CASHSHOP_DETAIL,
)
BY_PATH: dict[str, Endpoint] = {e.path: e for e in ALL}
