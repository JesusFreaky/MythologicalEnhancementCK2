-- Format for overwriting define values:
--
-- NDefines.NDiplomacy.DEMESNE_BASE_MAX_SIZE = 2.0


NDefines.NCharacter.WRONG_GOV_FORM_TAX_MOD = -0.25
NDefines.NCharacter.WRONG_GOV_FORM_LEVY_MOD = -0.25

NDefines.NEconomy.MIN_TRADE_POSTS = 6						-- Minimum number of max trade posts per patrician	
NDefines.NEconomy.PATRICIAN_CAMPAIGN_FUND_FACTOR = 7			-- The effect of money in the Campaign Fund on Doge elections (money * factor)
NDefines.NEconomy.PATRICIAN_AGE_RESPECT_FACTOR = 0.5			-- The effect of Age on the Respect value for Doge elections (age * age * factor)
NDefines.NEconomy.PATRICIAN_FAMILY_SHARES_REST = 1			-- Monthly Patrician Income, number of shares for adult male dynasty members in the Patrician's court
NDefines.NEconomy.LOOTER_SHIP_MAINT_MULT = 0.3				-- Religions that have looting have lower ship maintenance costs
	

NDefines.NMilitary.HOLDING_LEVY_SIZE_OWNER_MARTIAL_BASE = 0.90
NDefines.NMilitary.HOLDING_LEVY_SIZE_OWNER_MARTIAL_MULT = 0.02
	
NDefines.NMilitary.LEVY_MAINTENANCE_FACTOR = 1.2				-- General maintenance factor for levy troops
NDefines.NMilitary.MERCENARY_MAINTENANCE_FACTOR = 2.0			-- Maintenance factor for NORMAL mercenary units
NDefines.NMilitary.MERCENARY_HIRE_COST_FACTOR = 0.07			-- Hire cost factor for mercenary units
NDefines.NMilitary.VASSAL_SETTLEMENT_WARSCORE_MULTIPLIER = 0.1	-- Warscore worth for occupied vassals
NDefines.NMilitary.LOOT_TAX_MULTIPLIER = 2.5					-- Base gold looted from raided holdings is (tax * LOOT_TAX_MULTIPLIER) + (total building value * LOOT_BUILDING_MULTIPLIER)
NDefines.NMilitary.RETINUE_FROM_REALMSIZE = 4.8
NDefines.NMilitary.RETINUE_INCREASE_PER_TECH = 2.0
NDefines.NMilitary.RETINUE_HIRE_COST_MULTIPLIER = 0.05		-- Retinues are free to hire atm, but they cost a lot to reinforce
NDefines.NMilitary.RETINUE_REINFORCE_RATE = 0.05
NDefines.NMilitary.RETINUE_REINFORCE_COST = 1.0					-- Retinues cost while reinforcing.
NDefines.NMilitary.RETINUE_CONSTANT_COST = 0.5 					-- Retinues cost at all times

NDefines.NMilitary.LIGHT_INFANTRY_MORALE = 2
NDefines.NMilitary.LIGHT_INFANTRY_MAINTENANCE = 1.0
NDefines.NMilitary.LIGHT_INFANTRY_PHASE_SKIRMISH_ATTACK = 1
NDefines.NMilitary.LIGHT_INFANTRY_PHASE_MELEE_ATTACK = 3
NDefines.NMilitary.LIGHT_INFANTRY_PHASE_PURSUE_ATTACK = 3
NDefines.NMilitary.LIGHT_INFANTRY_PHASE_SKIRMISH_DEFENSE = 3
NDefines.NMilitary.LIGHT_INFANTRY_PHASE_MELEE_DEFENSE = 3
NDefines.NMilitary.LIGHT_INFANTRY_PHASE_PURSUE_DEFENSE = 2
NDefines.NMilitary.LIGHT_INFANTRY_GRAPHICAL_FACTOR = 1

NDefines.NMilitary.HEAVY_INFANTRY_MORALE = 5
NDefines.NMilitary.HEAVY_INFANTRY_MAINTENANCE = 3
NDefines.NMilitary.HEAVY_INFANTRY_PHASE_SKIRMISH_ATTACK = 0.25
NDefines.NMilitary.HEAVY_INFANTRY_PHASE_MELEE_ATTACK = 6
NDefines.NMilitary.HEAVY_INFANTRY_PHASE_PURSUE_ATTACK = 2
NDefines.NMilitary.HEAVY_INFANTRY_PHASE_SKIRMISH_DEFENSE = 5
NDefines.NMilitary.HEAVY_INFANTRY_PHASE_MELEE_DEFENSE = 4
NDefines.NMilitary.HEAVY_INFANTRY_PHASE_PURSUE_DEFENSE = 1
NDefines.NMilitary.HEAVY_INFANTRY_GRAPHICAL_FACTOR = 1.25

NDefines.NMilitary.PIKEMEN_MORALE = 6
NDefines.NMilitary.PIKEMEN_MAINTENANCE = 3
NDefines.NMilitary.PIKEMEN_PHASE_SKIRMISH_ATTACK = 0.1
NDefines.NMilitary.PIKEMEN_PHASE_MELEE_ATTACK = 5
NDefines.NMilitary.PIKEMEN_PHASE_PURSUE_ATTACK = 0.2
NDefines.NMilitary.PIKEMEN_PHASE_SKIRMISH_DEFENSE = 5
NDefines.NMilitary.PIKEMEN_PHASE_MELEE_DEFENSE = 8
NDefines.NMilitary.PIKEMEN_PHASE_PURSUE_DEFENSE = 2
NDefines.NMilitary.PIKEMEN_GRAPHICAL_FACTOR = 1.5

NDefines.NMilitary.LIGHT_CAVALRY_MORALE = 4
NDefines.NMilitary.LIGHT_CAVALRY_MAINTENANCE = 5
NDefines.NMilitary.LIGHT_CAVALRY_PHASE_SKIRMISH_ATTACK = 2.0
NDefines.NMilitary.LIGHT_CAVALRY_PHASE_MELEE_ATTACK = 4.5
NDefines.NMilitary.LIGHT_CAVALRY_PHASE_PURSUE_ATTACK = 10
NDefines.NMilitary.LIGHT_CAVALRY_PHASE_SKIRMISH_DEFENSE = 5
NDefines.NMilitary.LIGHT_CAVALRY_PHASE_MELEE_DEFENSE = 3
NDefines.NMilitary.LIGHT_CAVALRY_PHASE_PURSUE_DEFENSE = 8
NDefines.NMilitary.LIGHT_CAVALRY_GRAPHICAL_FACTOR = 1
	
NDefines.NMilitary.KNIGHTS_MORALE = 10
NDefines.NMilitary.KNIGHTS_MAINTENANCE = 9
NDefines.NMilitary.KNIGHTS_PHASE_SKIRMISH_ATTACK = 0.5
NDefines.NMilitary.KNIGHTS_PHASE_MELEE_ATTACK = 10
NDefines.NMilitary.KNIGHTS_PHASE_PURSUE_ATTACK = 6
NDefines.NMilitary.KNIGHTS_PHASE_SKIRMISH_DEFENSE = 8
NDefines.NMilitary.KNIGHTS_PHASE_MELEE_DEFENSE = 8
NDefines.NMilitary.KNIGHTS_PHASE_PURSUE_DEFENSE = 4
NDefines.NMilitary.KNIGHTS_GRAPHICAL_FACTOR = 3

NDefines.NMilitary.ARCHERS_MORALE = 1
NDefines.NMilitary.ARCHERS_MAINTENANCE = 1.5
NDefines.NMilitary.ARCHERS_PHASE_SKIRMISH_ATTACK = 5
NDefines.NMilitary.ARCHERS_PHASE_MELEE_ATTACK = 1
NDefines.NMilitary.ARCHERS_PHASE_PURSUE_ATTACK = 2
NDefines.NMilitary.ARCHERS_PHASE_SKIRMISH_DEFENSE = 3
NDefines.NMilitary.ARCHERS_PHASE_MELEE_DEFENSE = 2
NDefines.NMilitary.ARCHERS_PHASE_PURSUE_DEFENSE = 2
NDefines.NMilitary.ARCHERS_GRAPHICAL_FACTOR = 1
	
NDefines.NMilitary.SPECIAL_TROOPS_MORALE = 5
NDefines.NMilitary.SPECIAL_TROOPS_MAINTENANCE = 6
NDefines.NMilitary.SPECIAL_TROOPS_PHASE_SKIRMISH_ATTACK = 4
NDefines.NMilitary.SPECIAL_TROOPS_PHASE_MELEE_ATTACK = 3
NDefines.NMilitary.SPECIAL_TROOPS_PHASE_PURSUE_ATTACK = 7
NDefines.NMilitary.SPECIAL_TROOPS_PHASE_SKIRMISH_DEFENSE = 4
NDefines.NMilitary.SPECIAL_TROOPS_PHASE_MELEE_DEFENSE = 4
NDefines.NMilitary.SPECIAL_TROOPS_PHASE_PURSUE_DEFENSE = 7
NDefines.NMilitary.SPECIAL_TROOPS_GRAPHICAL_FACTOR = 1.5

NDefines.NMilitary.GALLEYS_MAINTENANCE = 100

NDefines.NMilitary.MORALE_COLLAPSE_THRESHOLD = 0.25
NDefines.NMilitary.ATTACK_TO_DAMAGE_MULT = 0.02
NDefines.NMilitary.MORALELOSS_FACTOR = 1.0
NDefines.NMilitary.NUMBER_OF_RETREAT_DAYS = 4
NDefines.NMilitary.LEVY_PERCENT_BEFORE_CAN_RAISE = 0.2

NDefines.NTechnology.BASE_NEIGHBOUR_SPREAD_BONUS = 0.10		-- bonus for each neighbour with the tech
NDefines.NTechnology.IDEAL_YEAR_LEVEL_0 = 850				-- the chance to get a progress to this level will increase after this date and decrease before it
NDefines.NTechnology.IDEAL_YEAR_LEVEL_8 = 1600
NDefines.NTechnology.IDEAL_YEAR_AHEAD_PENALTY_INVEST = 2.0	-- Percent increase in cost pre level ahead of ideal date

NDefines.NDisease.SMALL_TOWN_INCOME = 40.0 -- A coastal town with this income has no chance of starting an outbreak
NDefines.NDisease.BIG_TOWN_INCOME = 70.0 -- A coastal town with this income is always a candidate for starting an outbreak

NDefines.NDiplomacy.MAX_DUCHIES_LEGALLY_HELD = 6

NDefines.NCharacter.TREASURY_CHANCE_TO_DISAPPEAR_STANDARD = 0 -- Vanilla: 0.05
NDefines.NCharacter.TREASURY_CHANCE_TO_DISAPPEAR_NO_HEIR = 0		-- Chances that artifacts disappear on inheritance when the dying character doesn't have an heir

NDefines.NRulerDesigner =
{
	BASE_ATTRIB = 5,
	BASE_AGE = 16,
	BASE_FERTILITY = 0.5,
	BASE_HEALTH = 5.0,
	COST_ATTRIB = 0.0,
	COST_SON = 0.0,
	COST_DAUGHTER = 0.0,
	COST_MARRIED = 0.0,
	COST_FERTILITY = 0.0,
	COST_HEALTH = 0.0,
	COST_MONTHLY_PRESTIGE = 0.0,
	COST_MONTHLY_PIETY = 0.0,
	COST_MONTHLY_WEALTH = 0.0,
	COST_GLOBAL_TAX = 0.0,
	COST_CHURCH_OPINION = 0.0,
	COST_SPOUCE_OPINION = 0.0,
	COST_SEXAPPEAL_OPINION = 0.0,
	COST_DYNASTY_OPINION = 0.0,
	COST_VASSAL_OPINION = 0.0,
	COST_LIEGE_OPINION = 0.0,
	COST_INFIDEL_OPINION = 0.0,
	COST_OPPOSITE_TRAIT_OPINION = 0.0,
	COST_SAME_TRAIT_OPINION = 0.0,
	COST_SAME_RELIGION_OPINION = 0.0,
	COST_AMBITION_OPINION = 0.0,
	COST_TRIBAL_OPINION = 0.0,
	COST_UNREFORMED_TRIBAL_OPINION = 0.0,
	COST_GENERAL_OPINION = 0.0,
	COST_MUSLIM_OPINION = 0.0,
	COST_JEWISH_OPINION = 0.0,
	COST_CHRISTIAN_OPINION = 0.0,
    COST_ZOROASTRIAN_OPINION = 0.0,
	COST_MORALE_OFFENCE = 0.0,
	COST_MORALE_DEFENCE = 0.0,
	COST_DEFENCE = 0.0,
	MAX_AGE = 99
}