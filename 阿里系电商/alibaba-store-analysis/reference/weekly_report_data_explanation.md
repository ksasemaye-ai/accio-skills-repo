# Alibaba International Station Weekly Report Data Field Reference

## Overview

Weekly report data is returned via a unified aggregation API, with fields organized by report page code (`reportPageCode`).
API: `com.ali.crm.customer.api.data.service.ServiceReportService#queryReportAllData`

Report type: `reportType = "WEEKLY"` (weekly report) / `"MONTHLY"` (monthly report)

---

## Report Page Code Overview

| Code | Report Page Name |
|------|-----------------|
| STORE_DATA_OVERVIEW | Store Data Overview |
| STORE_DATA_OVERVIEW_MONTHLY | Store Data Overview (Monthly) |
| STORE_INFRASTRUCTURE_SITUATION | Store Infrastructure Status |
| ACTION_SUGGESTION | Action Suggestions |
| OPPORTUNITY_STAR_LEVEL_DATA_OVERVIEW | Inquiry Star Rating Data Overview |
| TRADE_STAR_LEVEL_DATA_OVERVIEW | Transaction Star Rating Data Overview |
| STORE_DIAGNOSIS | Store Diagnostics |
| PRODUCT_DATA_OVERVIEW | Product Data Overview |
| EXPOSURE_TOP10_PRODUCT_DATA | Top 10 Products by Exposure |
| CATEGORY_EXPANSION_SUGGESTION | Category Expansion Suggestions |
| HOT_PRODUCT_RECOMMEND | Hot Product Recommendations |
| BULLET_PRODUCT_RECOMMEND | Trending Product Targeted Recommendations |
| BUYER_DISTRIBUTION_DATA | Buyer Distribution Data |
| P4P_PLAN_OPTIMIZ_SUGGESTION | P4P Campaign Optimization Suggestions |
| P4P_SEARCH_WORD_OPTIMIZ_SUGGESTION | P4P Buyer Search Keyword Optimization Suggestions |
| WENDING_AND_TOP_EXPRESS_EFFECT_DATA | Wending & Top Express Performance Data |
| BRAND_AD_EFFECT_DATA | Brand Ad Aggregation Performance Data |
| BRAND_AD_OPPORTUNITY_RENEWAL_WORD | Brand Ad Opportunity - Renewal Keywords |
| BRAND_AD_OPPORTUNITY_NEW_OPPORTUNITY | Brand Ad Opportunity - New Opportunities |
| STORE_CONVERSION_RATE_ANALYSIS | Store Conversion Rate Analysis |
| STORE_COMMUNICATION_CONVERSION_OVERVIEW | Communication Conversion Data Overview |
| STORE_ACCOUNT_DATA_OVERVIEW | Store Sub-account Data Overview |
| BUSINESS_ASSISTANT_USAGE_DATA | Business Assistant Usage Overview |
| SUPPLY_PRODUCT_INTRODUCTION | Supply Chain Product Introduction |
| SUPPLY_MARKETING_INTRODUCTION | Supply Chain Marketing Campaign Introduction |
| SUPPLY_MARKETING_DRILL_DOWN | Supply Chain Marketing - Diamond Sharing Plan |
| FLOW_SOURCE_CHANNEL_ANALYSIS | Traffic Source Channel Analysis |
| P4P_DATA_OVERVIEW_1 | P4P Data Overview (1) |
| P4P_DATA_OVERVIEW_2 | P4P Data Overview (2) |
| FULL_SITE_PROMOTION_DATA_OVERVIEW | Full-site Promotion Data Overview |
| STORE_DETAIL_12_MONTHS | Store Performance Details - Last 12 Months |
| EMPLOYEE_MANAGEMENT | Employee Management |

---

## Module Field Details

### 1. STORE_DATA_OVERVIEW - Store Data Overview

Return type: Object

| Field | Description |
|-------|-------------|
| seImpsCntValue | Search exposure count |
| seImpsCntRivalAvg | Search exposure count - Industry average |
| seImpsCntRivalGood | Search exposure count - Industry top |
| seImpsCntCycleCrc | Search exposure count - WoW change |
| seImpsCntVsGood | Search exposure count - vs. Industry top |
| campImpsCntValue | Marketing exposure count |
| campImpsCntRivalAvg | Marketing exposure count - Industry average |
| campImpsCntRivalGood | Marketing exposure count - Industry top |
| campImpsCntCycleCrc | Marketing exposure count - WoW change |
| campImpsCntVsGood | Marketing exposure count - vs. Industry top |
| seClkCntValue | Search click count |
| seClkCntRivalAvg | Search click count - Industry average |
| seClkCntRivalGood | Search click count - Industry top |
| seClkCntCycleCrc | Search click count - WoW change |
| seClkCntVsGood | Search click count - vs. Industry top |
| pvCntValue | Store visit count |
| pvCntRivalAvg | Store visit count - Industry average |
| pvCntRivalGood | Store visit count - Industry top |
| pvCntCycleCrc | Store visit count - WoW change |
| pvCntVsGood | Store visit count - vs. Industry top |
| abCntValue | Inquiry buyer count |
| abCntRivalAvg | Inquiry buyer count - Industry average |
| abCntRivalGood | Inquiry buyer count - Industry top |
| abCntCycleCrc | Inquiry buyer count - WoW change |
| abCntVsGood | Inquiry buyer count - vs. Industry top |
| uvAbRate | Inquiry conversion rate |
| uvAbRateRivalAvg | Inquiry conversion rate - Industry average |
| uvAbRateRivalGood | Inquiry conversion rate - Industry top |
| uvAbRateCycleCrc | Inquiry conversion rate - WoW change |
| uvAbRateVsGood | Inquiry conversion rate - vs. Industry top |
| sucOrdAmt | Trade Assurance settled amount |
| sucOrdAmtRivalAvg | Trade Assurance settled amount - Industry average |
| sucOrdAmtRivalGood | Trade Assurance settled amount - Industry top |
| sucOrdAmtCycleCrc | Trade Assurance settled amount - WoW change |
| sucOrdAmtVsGood | Trade Assurance settled amount - vs. Industry top |
| crtOrdCnt | Draft order count |
| crtOrdCntRivalAvg | Draft order count - Industry average |
| crtOrdCntRivalGood | Draft order count - Industry top |
| crtOrdCntCycleCrc | Draft order count - WoW change |
| crtOrdCntVsGood | Draft order count - vs. Industry top |
| uvPayordRate | Payment conversion rate |
| uvPayordRateRivalAvg | Payment conversion rate - Industry average |
| uvPayordRateRivalGood | Payment conversion rate - Industry top |
| uvPayordRateCycleCrc | Payment conversion rate - WoW change |
| uvPayordRateVsGood | Payment conversion rate - vs. Industry top |

---

### 2. STORE_INFRASTRUCTURE_SITUATION - Store Infrastructure Status

Return type: Object

| Field | Description |
|-------|-------------|
| self7dImps | Search exposure volume |
| self7dVisitorUv | Visit count |
| self7dLUv | Visit conversion rate |
| self7dAb | Inquiry count |
| self7dDAb | Inquiry conversion rate |
| self7dAbPay | Transaction conversion rate |
| self7dSucOrdCnt | Trade Assurance order count |
| platformTotal | Total product count |
| platformGood | Premium product count |
| platformSuper | Trending product count |
| fiveMinReplyRate | Rapid reply rate (my store) |
| fiveMinReplyRateAvg | Rapid reply rate - Industry average |
| fiveMinReplyRate20th | Rapid reply rate - Industry top |
| replyTime | Average reply time (my store, unit: hours) |
| replyTimeAvg | Average reply time - Industry average |
| replyTime20th | Average reply time - Industry top |

---

### 3. STORE_DIAGNOSIS - Store Diagnostics

Return type: Object (StarLevelConclusionDto)

| Field | Description |
|-------|-------------|
| conclusion | Overall conclusion (e.g.: current assessed star rating, predicted star rating, downgrade risk) |
| advice | Star retention/upgrade advice summary |
| type | Star rating type used: `custom` = Inquiry star rating, `rts` = Transaction star rating |
| starAdviceVOList | Detailed recommendation action list |
| starAdviceVOList[].indicatorName | Metric name |
| starAdviceVOList[].adviceDetails | Optimization advice list for this metric |
| starAbilityVOList | Capability items and metric value list |
| starAbilityVOList[].abilityItem | Capability item name (e.g.: Product Strength, Marketing Strength, Transaction Strength, Service Strength) |
| starAbilityVOList[].abilityItemValue | Capability score (with unit, e.g. "96 points") |
| starAbilityVOList[].abilityItemPureValue | Capability score (numeric only) |
| starAbilityVOList[].abilityStarLevel | Star rating for this capability item |
| starAbilityVOList[].starIndicatorVOList | Specific metric list under this capability item |
| starAbilityVOList[].starIndicatorVOList[].indicatorName | Metric name |
| starAbilityVOList[].starIndicatorVOList[].indicatorValue | Store performance (with unit) |
| starAbilityVOList[].starIndicatorVOList[].indicatorPureValue | Store performance (numeric only) |
| starAbilityVOList[].starIndicatorVOList[].indicatorNextLevelAvgValue | Next level average (with unit) |
| starAbilityVOList[].starIndicatorVOList[].indicatorNextLevelAvgPureValue | Next level average (numeric only) |

---

### 4. OPPORTUNITY_STAR_LEVEL_DATA_OVERVIEW - Inquiry Star Rating Data Overview

Return type: Object (StarLevelDataOverviewDTO)

**starLevelDataDto - Star Rating Information**

| Field | Description |
|-------|-------------|
| star | Assessed star rating |
| realTimeStar | Predicted star rating |
| realTimeStarType | Current predicted star rating type: `custom` = Inquiry star rating, `rts` = Transaction star rating |
| customStar | Predicted inquiry star rating |
| rtsStar | Predicted transaction star rating |

**companyIndexesDto - Capability Metrics**

Structure is the same as starAbilityVOList in STORE_DIAGNOSIS, containing four capability items: Product Strength, Marketing Strength, Transaction Strength, and Service Strength, with their sub-metrics.

> Note: The Transaction Strength metrics for Inquiry star rating use last-90-day data (e.g. last 90 days on-site transaction amount), which differs from Transaction star rating (last 60 days).

---

### 5. TRADE_STAR_LEVEL_DATA_OVERVIEW - Transaction Star Rating Data Overview

Structure is identical to OPPORTUNITY_STAR_LEVEL_DATA_OVERVIEW. The difference is that Transaction Strength capability metrics use last-60-day data (e.g. last 60 days on-site transaction amount, last 60 days RTS payment conversion rate, etc.).

---

### 6. ACTION_SUGGESTION - Action Suggestions

Return type: Object

| Field | Description |
|-------|-------------|
| busCount | This week's inquiry volume |
| busCountRivalAvg | Industry average |
| busCountRivalGood | Industry top |
| shopSellData | Recent daily inquiry and transaction data list |
| shopSellData[].statDate | Statistics date |
| shopSellData[].busCount | Inquiry count (my performance) |
| shopSellData[].busCountRivalAvg | Inquiry count - Industry average |
| shopSellData[].busCountRivalGood | Inquiry count - Industry top |
| shopSellData[].orderCount | Transaction count (my performance) |
| shopSellData[].orderCountRivalAvg | Transaction count - Industry average |
| shopSellData[].orderCountRivalGood | Transaction count - Industry top |
| warningMaTask | Action suggestion task list |
| warningMaTask[].title | Task title (suggestion content) |
| warningMaTask[].status | Task completion status: `DONE` = Completed, `DOING` = In progress |
| warningMaTask[].actionUrl | Redirect link |
| warningMaTask[].coreTask | Whether it is a core task |

---

### 7. PRODUCT_DATA_OVERVIEW - Product Data Overview

Return type: Object

**productLayer - Product Tiers** (List)

| Field | Description |
|-------|-------------|
| stageCode | Product tier: `PLATFORM_SUPER` = Platform trending, `PLATFORM_GOOD` = Platform premium, `POTENTIAL` = Potential premium, `NORMAL` = Standard, `LOW_QUALITY` = Low quality |
| prodCnt | Product count in this tier |
| prodCntRatio | Store's product ratio in this tier |
| cateAvgProdCntRatio | Industry average product ratio in this tier |
| mainCateAvgProdCntRatio | Industry top product ratio in this tier |
| avgDuvCnt30d | Average visits per product in pool (last 30 days) |
| avgWideFbUv90d | Average TM + inquiry buyer count per product in pool (last 90 days) |
| avgPbCnt90d | Average paying buyer count per product in pool (last 90 days) |

**top5Category - Top 5 Product Categories** (List)

| Field | Description |
|-------|-------------|
| type | Product category (3-level path) |
| total | Product count |
| views | Total search exposure |
| clicks | Total search clicks |
| visitors | Total visitor count |
| inquiries | Total inquiry count |
| inquiriesRate | Total inquiry rate |

---

### 8. EXPOSURE_TOP10_PRODUCT_DATA - Top 10 Products by Exposure

Return type: List

| Field | Description |
|-------|-------------|
| subject | Product name |
| prodImage | Product main image URL |
| sumProdShowNum | Search exposure volume |
| sumProdFbNum | Inquiry count |
| sumProdFbRate | Inquiry rate |
| atmFbUv | TM consultation buyer count |
| isShowcase | Whether added to showcase (Y/N) |

---

### 9. CATEGORY_EXPANSION_SUGGESTION - Category Expansion Suggestions

Return type: List

| Field | Description |
|-------|-------------|
| sceneName | Scene name (English) |
| sceneNameCn | Scene name (Chinese, i.e. leaf category) |
| sceneId | Scene ID |
| statDate | Statistics date |
| top3HotKw | Opportunity category hot keywords (top 3, pipe-separated) |
| expImgUrl | Display image URL |
| needsIndex | Demand index |
| needsIndexQoq | Demand index - WoW change |
| needsIndexDayList | Demand index - Daily data (format: date:value\|date:value) |
| supplyIndex | Supply index |
| supplyIndexQoq | Supply index - WoW change |
| supplyIndexDayList | Supply index - Daily data |
| cateLv1Id / cateLv2Id / cateLv3Id / cateLeafId | Category ID (Level 1/2/3/Leaf) |
| cateLeafDesc | Leaf category name (English) |
| cateLeafCnDesc | Leaf category name (Chinese) |

---

### 10. HOT_PRODUCT_RECOMMEND - Hot Product Recommendations

Return type: List (grouped by scene)

| Field | Description |
|-------|-------------|
| sceneId | Scene ID |
| sceneNameCn | Scene name (Chinese) |
| hotProductList | Hot product list for this scene |
| hotProductList[].prodName | Product name |
| hotProductList[].prodImage | Product image URL |
| hotProductList[].priceRange | Product price range (e.g. "4.68~4.98", unit: USD) |
| hotProductList[].statDate | Statistics date |

---

### 11. BULLET_PRODUCT_RECOMMEND - Trending Product Targeted Recommendations

Return type: List

| Field | Description |
|-------|-------------|
| topicId | Topic ID |
| topicName | Topic name (Chinese) |
| priceTo | Maximum price (USD) |
| topicExpImgUrl | Topic display image URL |

---

### 12. BUYER_DISTRIBUTION_DATA - Buyer Distribution Data

Return type: Object, containing buyer geographic distribution lists across three dimensions

| Field | Description |
|-------|-------------|
| impsCnt | Exposure buyer geographic distribution (Top 10) |
| clickCnt | Store visit buyer geographic distribution (Top 10) |
| businessLeadsCnt | Inquiry buyer geographic distribution (Top 10) |
| Each list[].region | Country/region name |
| Each list[].cnt | Corresponding count |

---

### 13. P4P_PLAN_OPTIMIZ_SUGGESTION - P4P Campaign Optimization Suggestions

Return type: List

| Field | Description |
|-------|-------------|
| campaignTitle | Campaign name |
| campaignTypeName | Campaign type (e.g.: Search - Trending Product Boost, Search - Keyword Promotion) |
| impressionCnt | Exposure volume |
| fiClickCnt | Click count |
| ctr | Click-through rate |
| cpc | Average cost per click |
| onlineBudget | Spend |
| businessLeadsCnt | Potential inquiry volume |
| fiGrowthClickRate | L1+ click ratio |

---

### 14. P4P_SEARCH_WORD_OPTIMIZ_SUGGESTION - P4P Buyer Search Keyword Optimization Suggestions

Return type: Object, containing three categories of search keyword lists

| Field | Description |
|-------|-------------|
| HIGH_EXPOSURE_LOW_CLICK | High exposure, low click keyword list |
| LOW_EXPOSURE_HIGH_CLICK | Low exposure, high click keyword list |
| LOW_RELEVANCE | Low relevance keyword list |
| Each list[].keyword | Keyword |
| Each list[].impressionCnt | Exposure volume |
| Each list[].fiClickCnt | Click count |
| Each list[].ctr | Click-through rate |
| Each list[].cpc | Average cost per click |
| Each list[].cost | Spend |
| Each list[].businessLeadsCnt | Potential inquiry volume |
| Each list[].fiGrowthClickRate | L1+ click ratio |

---

### 15. WENDING_AND_TOP_EXPRESS_EFFECT_DATA - Wending & Top Express Performance Data

Return type: Object, containing two sub-objects

| Field | Description |
|-------|-------------|
| wendingEffectData | Wending performance data |
| topEffectData | Top Express performance data |

Both sub-objects share the same fields (WendingAndTopBrandDataDto):

| Field | Description |
|-------|-------------|
| impsCnt | Exposure count |
| clkCnt | Click count |
| dpvCnt | Store visit count |
| browsedCnt | Product detail view count |
| browsedProdCnt | Products viewed count |
| onlineWords | Active keyword count |
| yearPaymentAmount | Last 12 months spend |
| compareRatioImpsCnt | Exposure count - MoM change |
| compareRatioClkCnt | Click count - MoM change |
| compareRatioDpvCnt | Store visit count - MoM change |
| compareRatioBrowsedCnt | Product detail view count - MoM change |
| compareRatioBrowsedProdCnt | Products viewed count - MoM change |
| compareRatioOnlineWords | Active keyword count - MoM change |
| peerAverageImpsCnt | Exposure count - Industry average |
| peerAverageClkCnt | Click count - Industry average |
| peerAverageDpvCnt | Store visit count - Industry average |
| peerAverageBrowsedCnt | Product detail view count - Industry average |
| peerAverageBrowsedProdCnt | Products viewed count - Industry average |
| peerAverageOnlineWords | Active keyword count - Industry average |
| peerAverageYearPaymentAmount | Last 12 months spend - Industry average |
| peerTopImpsCnt | Exposure count - Industry top |
| peerTopClkCnt | Click count - Industry top |
| peerTopDpvCnt | Store visit count - Industry top |
| peerTopBrowsedCnt | Product detail view count - Industry top |
| peerTopBrowsedProdCnt | Products viewed count - Industry top |
| peerTopOnlineWords | Active keyword count - Industry top |
| peerTopYearPaymentAmount | Last 12 months spend - Industry top |

---

### 16. BRAND_AD_EFFECT_DATA - Brand Ad Aggregation Performance Data

Structure is identical to WENDING_AND_TOP_EXPRESS_EFFECT_DATA, with the same field definitions.

| Field | Description |
|-------|-------------|
| wendingBrandEffectData | Wending brand aggregation performance data |
| topBrandEffectData | Top Express brand aggregation performance data |

---

### 17. BRAND_AD_OPPORTUNITY_RENEWAL_WORD - Brand Ad Opportunity - Renewal Keywords

Return type: Object

| Field | Description |
|-------|-------------|
| wendingRenewWordVo | Wending renewal keyword data |
| topCanRenewWordVo | Top Express renewal keyword data |

Both sub-objects share the same fields:

| Field | Description |
|-------|-------------|
| canRenewStatisticsDesc | Renewal keyword statistics description (e.g. "Currently 8 keywords available for immediate renewal, 7 keywords available starting next month") |
| currentCanRenewStatisticsInfo | Current immediately renewable keyword count |
| nextMonthCanRenewStatisticsInfo | Next month renewable keyword count |
| canRenewWordList | Renewal keyword list |
| canRenewWordList[].keyword | Keyword |
| canRenewWordList[].channel | Placement channel (PC / Mobile) |
| canRenewWordList[].renewDesc | Renewal status (Immediate renewal available / Available starting next month) |
| canRenewWordList[].canRenewDeadlineCn | Renewal deadline |
| canRenewWordList[].localPrice | Discounted price |
| canRenewWordList[].baseLocalPrice | Original price |
| canRenewWordList[].discount | Discount |
| canRenewWordList[].currency | Currency |

---

### 18. BRAND_AD_OPPORTUNITY_NEW_OPPORTUNITY - Brand Ad Opportunity - New Opportunities

Return type: Object

| Field | Description |
|-------|-------------|
| wendingNewOpportunityInfoVoList | Wending new keyword list |
| topRankingInfoVoList | Top Express new keyword list |

Both lists share the same element fields:

| Field | Description |
|-------|-------------|
| keyword | Keyword |
| channel | Placement channel |
| purchaseAdvice | Purchase advice (e.g. "Available for reservation") |
| recReasons | Recommendation reasons list (e.g. "Inquiry volume ranks in top 30%") |
| localPrice | Discounted price |
| baseLocalPrice | Base price |
| discount | Discount |
| currency | Currency |

---

### 19. STORE_CONVERSION_RATE_ANALYSIS - Store Conversion Rate Analysis

Return type: List (by date, daily data for the last 30 days)

| Field | Description |
|-------|-------------|
| statDate | Statistics date |
| shopPv | Visit count (my performance) |
| shopPvRivalAvg | Visit count - Industry average |
| shopPvRivalGood | Visit count - Industry top |
| impsToVisitorRate | Visit conversion rate (my performance) |
| impsToVisitorRateRivalAvg | Visit conversion rate - Industry average |
| impsToVisitorRateRivalGood | Visit conversion rate - Industry top |
| busCount | Inquiry count (my performance) |
| busCountRivalAvg | Inquiry count - Industry average |
| busCountRivalGood | Inquiry count - Industry top |
| visitorToBusRate | Inquiry conversion rate (my performance) |
| visitorToBusRateRivalAvg | Inquiry conversion rate - Industry average |
| visitorToBusRateRivalGood | Inquiry conversion rate - Industry top |
| orderCount | Transaction count (my performance) |
| orderCountRivalAvg | Transaction count - Industry average |
| orderCountRivalGood | Transaction count - Industry top |
| busToOrdRate | Order conversion rate (my performance) |
| busToOrdRateRivalAvg | Order conversion rate - Industry average |
| busToOrdRateRivalGood | Order conversion rate - Industry top |

---

### 20. STORE_COMMUNICATION_CONVERSION_OVERVIEW - Communication Conversion Data Overview

Return type: Object

**coreDataIndicatorsComparisonDto - Core Metrics & Industry Comparison**

| Field | Description |
|-------|-------------|
| statsDate | Statistics date |
| fiveMinReplyRate | Rapid reply rate (current value) |
| fiveMinReplyRateAvg | Rapid reply rate - Industry average |
| fiveMinReplyRate20th | Rapid reply rate - Industry top |
| fiveMinReplyRateLastMonth | Rapid reply rate - vs. Last month |
| replyTime | Average reply time (current value, unit: hours) |
| replyTimeAvg | Average reply time - Industry average |
| replyTime20th | Average reply time - Industry top |
| replyTimeLastMonth | Average reply time - vs. Last month |
| evaluationScore | Service satisfaction (current value) |
| evaluationScoreAvg | Service satisfaction - Industry average |
| evaluationScore20th | Service satisfaction - Industry top |
| evaluationScoreLastMonth | Service satisfaction - vs. Last month |
| buyerRnrRate | Buyer read-but-not-replied rate (current value) |
| buyerRnrRateAvg | Buyer read-but-not-replied rate - Industry average |
| buyerRnrRate20th | Buyer read-but-not-replied rate - Industry top |
| buyerRnrRateLastMonth | Buyer read-but-not-replied rate - vs. Last month |
| buyerAb3Rate | Inquiry conversion rate (current value) |
| buyerAb3RateAvg | Inquiry conversion rate - Industry average |
| buyerAb3Rate20th | Inquiry conversion rate - Industry top |

**sellerChatQualityCheckDto - Abnormal Chat Session Alerts**

| Field | Description |
|-------|-------------|
| offlineMsgCount | Offline redirect message count |
| evaluateUnsatisfiedCount | Unsatisfied rating count |
| onlyHiCount | Greeting-only message count |
| repeatReplyCount | Duplicate reply count |
| replyOver12hCount | Over 12 hours without reply count |
| notFollowCount | Not followed up count |

---

### 21. STORE_ACCOUNT_DATA_OVERVIEW - Store Sub-account Data Overview

Return type: List (one entry per sub-account)

| Field | Description |
|-------|-------------|
| firstName | First name |
| lastName | Last name |
| loginId | Login ID |
| statsDate | Statistics date |
| newBuyerNum | New inquiry communication buyer count |
| buyerAb3Rate | Inquiry conversion rate |
| fiveMinReplyRate | Rapid reply rate |
| replyTime | Average reply time (unit: hours) |
| evaluationScore | Service evaluation score |
| buyerRnrRate | Buyer read-but-not-replied rate |

---

### 22. BUSINESS_ASSISTANT_USAGE_DATA - Business Assistant Usage Overview

Return type: Object

| Field | Description |
|-------|-------------|
| dateRange | Statistics date range |
| usageConsumption | Usage consumption list |
| usageConsumption[].benefitCategory | Benefit category (e.g. "i-coin count") |
| usageConsumption[].benefitType | Benefit type (e.g. "Package top-up") |
| usageConsumption[].usedPoints | Used amount |
| usageConsumption[].remainingPoints | Remaining amount |
| functionUsageList | Feature usage list |
| functionUsageList[].abilityCode | AI capability name (e.g. "Visitor reception", "Auto reception", "Proactive follow-up", etc.) |
| functionUsageList[].usageCount | Call count |
| functionUsageList[].adoptionRate | Adoption rate (percentage; "--" when no data) |
| functionUsageList[].useRatio | Usage ratio (decimal) |

---

### 23. SUPPLY_PRODUCT_INTRODUCTION - Supply Chain Product Introduction

Return type: Map

| Field | Description |
|-------|-------------|
| ta_ord_amt_3m | Last 30 days transaction volume (USD) |
| is_ta_cust | Whether Trade Assurance basic is activated (Y/N) |
| is_taplus_admit | Whether eligible for Trade Assurance upgrade (Y/N) |
| taplus_suggestion | Upgrade suggestions list (string array) |
| taplus_action | Upgrade action recommendations list (string array) |

> Rendering logic: When `is_ta_cust=N`, show basic activation guide; when `is_ta_cust=Y`, show basic usage suggestions; when `is_taplus_admit=Y`, additionally show upgrade suggestions.

---

### 24. SUPPLY_MARKETING_INTRODUCTION - Supply Chain Marketing Campaign Introduction

Return type: Map, use the `service_fee_right` field (list, display first two entries)

| Field | Description |
|-------|-------------|
| fwffd_target_data | Last 90 days target settled amount (USD) |
| fwffd_current_data | Current settled amount (USD) |
| fwffd_quantity | Trade Assurance basic service fee cap amount |
| fwffd_start_time | Last 90 days start date |
| fwffd_end_time | Last 90 days end date |

> Difference can be calculated via `fwffd_target_data - fwffd_current_data`.

---

### 25. SUPPLY_MARKETING_DRILL_DOWN - Supply Chain Marketing - Diamond Sharing Plan

Return type: Map

| Field | Description |
|-------|-------------|
| zx_target_data | Annual online transaction target (USD) |
| zx_current_data | Current completion value (USD) |

> Fiscal year cycle: April 1 to March 31 of the following year. Difference can be calculated via `zx_target_data - zx_current_data`.

---

### 26. FLOW_SOURCE_CHANNEL_ANALYSIS - Traffic Source Channel Analysis

Return type: List (one entry per channel)

| Field | Description |
|-------|-------------|
| statDate | Statistics date |
| channelType | Channel name (Chinese, e.g. "Search", "System Recommendation", "Direct Visit", etc.) |
| channelTypeRoot | Channel root category (for grouping) |
| detailUv | Visitor count |
| detailUvCycleCrc | Visitor count - WoW change |
| tmUv | TM consultation buyer count |
| tmUvCycleCrc | TM consultation buyer count - WoW change |
| fbUv | Inquiry buyer count |
| fbUvCycleCrc | Inquiry buyer count - WoW change |
| uvAbRate | Inquiry conversion rate |
| uvAbRateCycleCrc | Inquiry conversion rate - WoW change |

Main channel types: Search, System Recommendation, Campaign, Inquiry, Trade Assurance, On-site Favorites, Direct Visit, In-store, Off-site, Other, and various marketing channels (Saving Spotlight, Weekly Deals, Top-Ranking Products/Suppliers, New Arrival, etc.).

---

### 27. P4P_DATA_OVERVIEW_1 / P4P_DATA_OVERVIEW_2 - P4P Data Overview

Both modules share the same structure; the difference is the industry benchmark scope (1 uses the main Level-2 category, 2 uses the Level-3 category).

Return type: Object, containing two sub-objects

**peerExposureAndClick - Exposure & Click Data**

Each metric includes three dimensions: `main` (self), `_nd_peer_average` (industry average), `_nd_peer_top` (industry Top 10):

| Field | Description |
|-------|-------------|
| impressionCnt | Exposure volume |
| fiClickCnt | Click count |
| ctr | Click-through rate |
| cpc | Average cost per click |
| cost | Ad spend |
| businessLeadsCnt | Potential inquiry volume |
| fiGrowthClickRate | L1+ click ratio |
| c2f2 | Click-to-inquiry rate |
| cvr2 | Click-to-inquiry count |
| timeUs | Statistics time range |

**peerClickAndEnquiry - Click & Inquiry Data** (P4P_DATA_OVERVIEW_2 specific)

Each metric includes `main`, `_peer_average`, `_peer_top`, as well as `_compare_amount.32d` (WoW change amount) and `_compare_ratio.32d` (WoW change ratio):

| Field | Description |
|-------|-------------|
| impsCnt | Search exposure volume |
| clkCnt | Search click count |
| pv | Store visit count |
| uv | Store visitor count |
| fbCnt | Inquiry count |
| fbUv | Inquiry buyer count |
| ctr | Click-through rate |
| cateLv1Desc / cateLv2Desc / cateLv3Desc | Category name (Level 1/2/3) |
| compLevel | Competition level |
| compStar | Competition star rating |

---

### 28. FULL_SITE_PROMOTION_DATA_OVERVIEW - Full-site Promotion Data Overview

Return type: Object (p4PDetailVOMap)

Each metric includes three dimensions: `main` (self), `peerAverage` (industry average), `peerTop` (industry top). Key metrics:

| Field | Description |
|-------|-------------|
| impressionCnt | Exposure volume |
| fiClickCnt | Click count |
| ctr | Click-through rate |
| cpc | Average cost per click |
| cost | Ad spend |
| businessLeadsCnt | Potential inquiry volume |
| fiGrowthClickRate | L1+ click ratio |
| c2f2 | Click-to-inquiry rate |
| cvr2 | Click-to-inquiry count |
| timeUs | Statistics time range |

---

### 29. STORE_DETAIL_12_MONTHS - Store Performance Details - Last 12 Months

Return type: List (one entry per month, 12 total)

| Field | Description |
|-------|-------------|
| statDateRange | Month (format: YYYY-MM) |
| statDate | Month start date |
| shopPv | Visit count |
| shopUv | Visitor count |
| searchImps | Search exposure volume |
| p4pExposureCnt | P4P exposure volume |
| totalImpsCnt | Total exposure volume |
| natureExposureCnt | Organic exposure volume |
| campMeetImps | Marketing exposure volume |
| totalClkCnt | Total click count |
| natureClickCnt | Organic click count |
| p4pClickCnt | P4P click count |
| searchClicks | Search click count |
| campMeetClicks | Marketing click count |
| impsToVisitoRate | Visit conversion rate |
| busCount | Inquiry count |
| busByrCnt | Inquiry buyer count |
| visitorToBusRate | Inquiry conversion rate |
| uvAbRate | Inquiry conversion rate (UV dimension) |
| fbUv | Inquiry buyer count |
| fbPv | Inquiry session count |
| tmUv | TM consultation buyer count |
| orderCount | Transaction count |
| orderAmount | Transaction amount (USD) |
| busToOrdRate | Order conversion rate |
| uvPayordRate | Payment conversion rate (UV dimension) |
| abPayordRate | Inquiry-to-payment conversion rate |
| addCartCnt | Add-to-cart count |
| addCartByrCnt | Add-to-cart buyer count |
| fst5minReplyRate30d | Rapid reply rate |
| replyRate | Reply rate |
| avgReplyTime | Average reply time (hours) |
| highQualityFbUvRate | High-quality inquiry rate |
| highQualityShopUvRate | High-quality visitor rate |

---

### 30. EMPLOYEE_MANAGEMENT - Employee Management

Return type: List (one entry per sub-account)

| Field | Description |
|-------|-------------|
| fullName | Sub-account name |
| loginId | Login ID (not displayed, for identification only) |
| memberSeq | Member sequence number |
| impression | Product exposure volume |
| clicks | Product click count |
| totalProductCount | Total product count |
| newProductCount | New products published |
| alterProductCount | Products modified |
| fbPv | Inquiry count |
| uvFbAtm | TM consultation buyer count |
| reviewedRfq | RFQ approved count |
| fst5minReplyRate30d | Rapid reply rate |
| replyRate | Reply rate |
| replyAvgTime | Average reply time (hours) |
| onlineTime | Online time (hours) |
| rcvdAmt | Settled amount (USD) |
| drawupMordCnt | Draft order count |
| prepayMordCnt | Prepayment order count |
| busToOrdRate | Order conversion rate |
| opAppTime | App operation time (hours) |
| opPcTime | PC operation time (hours) |

---

### 31. STORE_DATA_OVERVIEW_MONTHLY - Store Data Overview (Monthly)

Return type: List (one entry per month)

Each entry contains two sub-modules:

**productData - Product Tier Data** (structure same as productLayer in PRODUCT_DATA_OVERVIEW)

**storeOverviewData - Store Core Metrics**

Each metric includes `value` (self), `rivalAvg` (industry average), `rivalGood` (industry top), `cycleCrc` (WoW/MoM change), `level` (comparison level, some metrics only):

Key metrics are generally consistent with STORE_DETAIL_12_MONTHS, with additional fields:

| Field | Description |
|-------|-------------|
| statDateRange | Month (format: YYYY-MM) |
| nrOrdCnt30d | Last 30 days new buyer order count |
| onTimeRate30d | Last 30 days on-time shipment rate |
| visitorPremiseOrderCount | Visitor-based order count |
| visitorPremiseBusCount | Visitor-based inquiry count |
| impsToClickRate | Exposure-to-click rate |
| level | Metric comparison level (`data.adviser.cate.compare.excellent` = Excellent, `data.adviser.cate.compare.medium` = Average, `data.adviser.cate.compare.lower` = Below average) |

---

## General Notes

- **WoW/MoM change fields** (cycleCrc / CycleCrc): Positive values indicate growth, negative values indicate decline. E.g. `0.35` means 35% WoW growth, `-0.2` means 20% WoW decline.
- **vs. Industry top fields** (vsGood): Negative values indicate below industry top level. E.g. `-0.9992` means approximately 99.9% below industry top.
- **null values**: Some fields return null when data is insufficient or not applicable. Null checks are required during analysis; display as "No data available" or omit.
- **Industry comparison benchmark**: All industry average (RivalAvg/peerAverage) and industry top (RivalGood/peerTop) values are based on same-period data from the merchant's primary Level-2 category.
