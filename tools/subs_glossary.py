"""Word knowledge for the subtitle translator (tools/transcribe.py, two-step mode).

A small model ignores most of a long glossary. So the words are kept here as rules, and each one is
used where it matters:

  notes_for()  before translating: the notes for the words that occur in THESE lines go right next
               to them, instead of the whole list in every request
  problems()   after translating: a line whose English proves a known mistake (生 as "naked", his
               question as "I…") is asked again on its own, with the note

A rule: (Japanese regex, note for the model, "bad" regex, "need" regex, when)
  bad    English that proves the line wrong ("" = nothing does)
  need   English of which something must appear ("" = no demand)
  when   "" always · "sex" only in a sex scene · "M" / "F" only a line in that voice · combined "sex M"
Everything is matched on the line alone; keep the Japanese narrow, a wrong note does harm too.
No dependencies."""
import re

_RULES = [
    # --- sex: what is done
    (r"(?<![一-龥])生(?=[でがはのだじ、。?？!！]|$|挿入|ハメ|チン|ちん|中)(?!で見|放送|ビール)", "生 in sex = raw, bareback, without a condom",
     r"\b(naked|nude|fresh|live|alive|life|birth|student)\b", "", "sex"),
    (r"ゴム", "ゴム = condom", r"\b(gum|rubber(?! on| off)|elastic)\b", "", ""),
    (r"中出し|中に出|中で出", "中に出す = cum inside", r"\b(pull|put|take|let|get) (it )?out\b", r"\b(inside|creampie|in me|in you|in her)\b", ""),
    (r"外に出", "外に出す = pull out and cum outside", "", r"\b(out|outside)\b", "sex"),
    (r"(?<!外)(?:口|顔|胸|お腹|舌|お尻|おっぱい)の?(?:中|上)?に.{0,2}出(?!会|か|て(?:き|く))", "…に出す = cum in / on …; not \"pull out\"",
     r"\bpull\b|\b(put|take|let|get) (it )?out\b", "", "sex"),
    (r"^(?!.*(?:鼻水|鼻|汗|涙|息|母乳|赤ちゃん|子供|風呂|声|音|動画|ネット|どこにも)).*?出(?:すよ|しそう|しちゃ|していい|した(?:い|ら)?[。!！?？]*$|ちゃ(?:う|った|い)|そう|る[。!！?？]*$)", "出す / 出る said by the man in sex = cum",
     r"\b(leave|leaving|go out|get out|put (it )?out|come out|take (it )?out|appear|release)\b", "", "sex M"),
    (r"^(?!.*(?:鼻水|鼻|汗|涙|息|母乳|赤ちゃん|子供|風呂|声|音|動画|ネット|どこにも)).*?(?<!外に)(?<!中に)出(?:ちゃ(?:う|った|い)|そう|る[。!！?？]*$|た[。!！?？]*$|てる|てき)", "出る said by or about the woman in sex = squirt, or it's coming out; not \"leave\"",
     r"\b(leave|leaving|left|go out|get out|appear)\b", "", "sex F"),
    (r"イ(?:っちゃ|って(?!る人)|った|く(?!つ|ら|ン)|きそう|きます|きたい|けそう|ける|かせ|こう)|いっちゃ(?:う|い|った)|逝", "イク = cum (orgasm)",
     r"\b(go|goes|gone|went|leave|leaving|left|say|said)\b|\bgoing\b(?! to (?:cum|come))", "", "sex"),
    (r"^(?:(?:あ+|もう|だめ|ダメ|やばい|気持ちいい|また|一緒に|すぐ|本当に|ほんとに)[、。,\s]*)*行(?:く|っちゃう?|っちゃった|きそう|きます|っていい|った)(?:[よねのかなぁ、。!！?？〜]|行く|です|ですか)*$",
     "行く in sex = cum (orgasm)", r"\b(go|goes|gone|went|leave|leaving|left)\b|\bgoing\b(?! to (?:cum|come))", "", "sex"),
    (r"行かせ|イかせ|いかせて", "行かせる = make (someone) cum", r"\b(go|going|let|send|leave)\b", "", "sex"),
    (r"濡れ", "濡れる = get wet", "", r"\b(wet|wetter|soak|soaked|soaking|drip|dripping|drenched|moist|damp)\b", ""),
    (r"寝て(?:る|ます|きた|きちゃ|んじゃ|んの)|寝てしまっ|(?:も|ちゃ)寝た|^寝た[?？]", "in sex this is mostly misheard 濡れてる = wet", r"\b(asleep|sleep|sleeping|slept|nap)\b", "", "sex"),
    (r"(?:入れ|挿れ|いれ)(?:て(?!る)|たい|ちゃ|よう|る)", "入れる = put it in (the cock)", r"\b(insert|inserting|inserted|enter|entering|include|add)\b", "", "sex"),
    (r"(?<!力)(?<!力が)入っ(?:て|た|ちゃ)", "入ってる = it's in, inside", r"\b(insert|inserted|enter|entered|joined|included)\b", "", "sex"),
    (r"立って(?:る|き|ます|ん)|立っちゃ|立ちゃ|勃(?:っ|起|ち)", "立つ of the cock = get hard, be hard", r"\b(stand|stands|standing|stood|upright)\b", "", "sex"),
    (r"舐め|なめ(?:て|た|る|ら)", "舐める = lick, suck", r"\b(lame|insult|underestimate)\b", r"\b(lick|licks|licked|licking|suck|sucks|sucked|sucking|tongue|mouth|eat|eating|taste|blowjob|head)\b", ""),
    (r"咥え|くわえ", "咥える = take it in the mouth, suck", r"\b(add|adding|hold|bite|include)\b", r"\b(mouth|suck|sucks|sucked|sucking|lips|blow|blowjob)\b", ""),
    (r"加え(?:て|た|る)|食われ", "in sex this is mostly misheard 咥える = suck", r"\b(add|adding|added|eaten)\b", "", "sex"),
    (r"しゃぶ", "しゃぶる = suck", "", r"\b(suck|sucks|sucked|sucking|mouth|blow|blowjob)\b", ""),
    (r"フェラ|フィラ|フィーラー|ダブルフェア", "フェラ = blowjob", "", r"\b(blow ?jobs?|suck|sucking|oral|head|blow|mouth)\b", ""),
    (r"手(?:こき|コキ)", "手こき = handjob", "", r"\bhand|\bjerk|\bstrok", ""),
    (r"オナニ|オナる|オナっ|自慰", "オナニー = masturbate", "", r"\b(masturbat\w*|touch\w* (myself|yourself|herself|himself)|jerk\w*|play\w* with)\b", ""),
    (r"エッチ(?:する|した|して|しよ|し(?:たい|ます|ちゃ)|をする|をし)", "エッチする = have sex", r"\b(naughty|dirty|lewd|etch|pervert)\b", "", ""),
    (r"セックス", "", "", r"\b(sex|fuck\w*|made love|making love|make love)\b", ""),
    (r"騎乗位|騎上位|気上位|きじょうい", "騎乗位 = cowgirl, riding on top", r"\bmissionary\b", r"\b(cowgirl|on top|rid\w+)\b", ""),
    (r"正常位|性上位|正上位|せいじょうい", "正常位 = missionary", r"\bcowgirl\b", r"\bmissionary\b", ""),
    (r"バック(?:で|が|から|の|は|も|、|。|$)", "バック in sex = doggy style, from behind", r"\b(bags?|backpack|back up)\b", "", "sex"),
    (r"四つん|つんばい|四つ這い|よつんば", "四つん這い = get on all fours", "", r"\b(all fours|hands and knees|doggy)\b", ""),
    (r"後から|後ろから", "後ろから (misheard 後から) = from behind", r"\b(later|afterwards?|after)\b", "", "sex"),
    (r"挿入", "挿入 = put it in", r"\binsert\w*\b", "", ""),
    (r"ぶっかけ|顔射", "顔射 = cum on the face", "", r"\b(cum\w*|facial|face)\b", ""),
    (r"潮(?!気|風)", "潮 = squirt", r"\b(tide|salt|sea)\b", r"\bsquirt\w*\b", ""),
    (r"塩(?:吹|を|が|は|も|出|渡|足|[、。?？!！]|$)", "塩 in sex is misheard 潮 = squirt", r"\b(salt|salty|tide)\b", "", "sex"),
    (r"かき出|書き出|かきだ|かけだ|掻き出", "かき出す = scoop it (the cum) out", r"\b(write|writing|wrote|written)\b", "", ""),
    (r"焦らさ|焦らし|じらさ|じらし", "焦らす = tease", r"\b(rush|hurry|impatient|panic)\b", "", ""),
    (r"^(?!.*肩).*揉(?:ん|ま|み|む)", "揉む = squeeze, grope", r"\bmassag\w*\b", "", ""),
    (r"しごい|しごか|しごく|シゴ", "しごく = stroke the cock, jerk off", r"\b(scold|work|train|discipline)\b", "", ""),
    (r"開いて|広げて", "", r"\b(open the (door|radio)|turn on)\b", "", "sex"),

    # --- sex: how it feels
    (r"気持ちいい|気持ち良", "気持ちいい = feels good", "", r"\b(good|great|nice|amazing|better|best|well|pleasure|wonderful|comfortable|love)\b", ""),
    (r"感じ(?:る|て(?:る|ます|き|ん)|ちゃ|やす)(?:[?？。!！]|$|ところ|とこ|んです|の|ん)", "感じる here = feel it, be turned on, be sensitive", r"\bvibes?\b|\batmosphere\b", "", "sex"),
    (r"キツ(?:い|く|キツ)|きつ(?:い|く)|キツ[。!！]*$", "キツい in sex = tight", r"\b(intense|harsh|tough|tiring|rough|painful|difficult|strict)\b", "", "sex"),
    (r"締ま|締め(?:て|つけ)", "締まる = be tight, squeeze", r"\b(close|closed|closing|shut|deadline)\b", "", "sex"),
    (r"(?<!の)奥(?!さん|様|歯)", "奥 = deep inside", r"\b(wife|back|far end)\b", "", "sex"),
    (r"先っぽ|先っちょ", "先っぽ = the tip", "", r"\btip\b|\bhead\b", ""),
    (r"ムラムラ|むらむら", "ムラムラ = horny", "", r"\b(horny|turned on|aroused|in the mood|excited)\b", ""),
    (r"(?:欲求|よっきゅう)不満", "欲求不満 = sexually frustrated", "", r"\b(frustrat\w+|horny)\b", ""),
    (r"敏感", "敏感 = sensitive", "", r"\bsensitiv\w+\b", ""),
    (r"性欲", "性欲 = sex drive", r"\b(desire for life|greed)\b", r"\b(sex|sexual|libido|horny|lust)\b", ""),
    (r"性癖", "性癖 = kink, what turns (someone) on", r"\bhabits?\b", "", ""),
    (r"性感帯|(?:生|正|静)感帯", "性感帯 = erogenous zone, most sensitive spot", "", r"\b(erogenous|sensitive|turns? (you|me) on)\b", ""),
    (r"ビクビク|ビクン|ヒクヒク", "ビクビク / ヒクヒク = twitching", r"\b(scared|afraid|nervous|big)\b", "", "sex"),
    (r"びしょ|ビショ|びちょ|ビチョ|ぐしょ|グショ|ぐちょ|グチョ|ぴちょ|ピチョ", "びちょびちょ = soaking wet", "", r"\b(wet|soak\w*|drip\w*|drench\w*|sloppy|mess\w*)\b", ""),
    (r"糸(?:引|を引)", "糸引いてる = it's so wet it's stringy", r"\b(thread|yarn|string)\b(?!y)", "", "sex"),

    # --- the body
    (r"(?:お)?(?:まんこ|マンコ|まんまん)", "まんこ = pussy", "", r"\b(pussy|cunt|pussies)\b", ""),
    (r"マンゴー|おまけ|わんこ|あんこ|おまんま|アンモン|マント", "in sex this is misheard まんこ = pussy", r"\b(mango(es)?|bonus|extra|free gift|dogs?|puppy|beans?|paste|cape|coat|rice|ammon)\b", "", "sex"),
    (r"マン汁|まん汁", "マン汁 = pussy juice", "", r"\b(juices?|wet\w*|pussy)\b", ""),
    (r"ちんちん|チンチン|ちんこ|チンコ|ちんぽ|チンポ|おちん|オチン|肉棒", "ちんちん / ちんぽ = cock", r"\b(chin|tin|ding|wee-?wee|chicken)\b", r"\b(cocks?|dicks?|penis|hard-on|it|him|one|this|that)\b", ""),
    (r"チキン", "in sex this is misheard ちんちん = cock", r"\bchicken\b", "", "sex"),
    (r"チケット", "in sex this is misheard 乳首 = nipple", r"\btickets?\b", "", "sex"),
    (r"乳首|ちくび|チクビ|ちくみ|チクメ|しくべ|しくび|仕組(?=を|触|舐|も)", "乳首 = nipple", r"\b(cock|clit|dick|balls)\b", r"\bnipples?\b", ""),
    (r"おっぱい|オッパイ", "おっぱい = tits, boobs", "", r"\b(tits?|titties|boobs?|breasts?|chest|rack|bust)\b", ""),
    (r"クリ(?=[がをはもにのっ、。?？!！]|$|ちゃん|トリス)", "クリ = clit", r"\b(cream|chestnuts?|christmas)\b", r"\bclit\w*\b", "sex"),
    (r"栗(?!色|毛)|クリーム", "in sex this is misheard クリ = clit", r"\b(chestnuts?|cream)\b", "", "sex"),
    (r"ケツ", "ケツ = ass", r"\b(tip|end)\b", r"\b(ass|butt|asshole|bum)\b", ""),
    (r"お尻", "お尻 = ass, butt", "", r"\b(ass|asses|butt|bum|booty|behind|asshole|cheeks)\b", ""),
    (r"腰(?!痛|が痛)", "腰 = hips", "", "", "sex"),
    (r"裏筋", "裏筋 = the underside of the cock", r"\b(back|muscle|spine)\b", "", ""),
    (r"金玉|きんたま|キンタマ", "金玉 = balls", "", r"\b(balls?|nuts)\b", ""),
    (r"精神(?:だ|です|[、。!！?？]|$)", "in sex this is misheard 精子 = cum", r"\b(spirit|mind|mental)\b", "", "sex"),
    (r"精子|ザーメン|精液", "精子 = cum", r"\b(spirit|mental|mind)\b", r"\b(cum|sperm|semen|load)\b", ""),
    (r"写生|射精", "射精 (misheard 写生) = cum, ejaculate", r"\b(sketch\w*|draw\w*|still life|photo\w*|paint\w*)\b", "", ""),
    (r"我慢汁|我慢じる|先走|咲き走|アンジュル|マンジュル|かまぼこ汁|卵汁|たまご汁", "我慢汁 / 先走り = precum", r"\b(patien\w+|endur\w+|rush\w*|ahead|bear)\b", "", "sex"),
    (r"(?:アンダー|まん|マン|下の|ここの)毛|陰毛", "= pubic hair", "", r"\b(hair|hairy|bush|pubic|pubes|shav\w+)\b", ""),
    (r"剃っ|パイパン", "剃ってる / パイパン = shaved", "", r"\b(shav\w+|bald|smooth|hairless|bare)\b", ""),
    (r"(?:唾|つば|粒)(?:液|を|が|垂|出|つけ)", "唾 (misheard 粒) = spit", r"\b(grains?|drops?|brim|squirt\w*|swallow)\b", "", "sex"),
    (r"^ベル[、。!！?？]*$|ベル(?:出|だし|を出)", "in sex this is misheard ベロ = tongue", r"\bbells?\b", "", "sex"),
    (r"ベロ(?!ベロ)|(?:^|[^一-龥])舌", "ベロ / 舌 = tongue", r"\b(bell|velo|below|under)\b", r"\b(tongue|lick\w*|kiss\w*|french|mouth)\b", ""),
    (r"谷間|タニマ", "谷間 = cleavage", r"\b(valley|tanima|gap)\b", "", ""),
    (r"巨乳", "巨乳 = big tits", "", r"\b(big|huge|busty|large|tits|boobs|breasts)\b", ""),
    (r"カップ(?!ル|麺|ラーメン|焼)", "カップ = bra cup size (Eカップ = E cup; いいカップ is misheard Eカップ)", r"\b(how many cups|good cup|nice cup|cups? of|coffee|couple|glass)\b", r"\b(cup|cups|bra|size|[A-K])\b", ""),
    (r"母乳", "母乳 = breast milk", "", r"\bmilk\w*\b", ""),

    # --- toys, clothes, poses
    (r"電マ|テンマ|デンマ|電[魔間]", "電マ = wand vibrator", r"\b(phone|call|tomato|train|electric(ity)?|denmark|tenma)\b", "", ""),
    (r"電話(?:で|を|が)?(?:当|あて|気持|押|グリ|攻|イ|行|逝|持ったまま|使って)|電話が好き", "here 電話 is misheard 電マ = wand vibrator", r"\b(phone|call\w*)\b", "", "sex"),
    (r"ローター", "ローター = small vibrator", r"\b(rotor|router|motor|rotator)\b", "", ""),
    (r"バイブ", "バイブ = vibrator", r"\bvibes?\b", "", ""),
    (r"パンツ|パンティ", "パンツ = panties, underwear; never \"pants\"", r"\b(pants|trousers)\b", "", ""),
    (r"下着", "下着 = underwear", r"\b(undershirt|bottoms)\b", r"\b(underwear|panties|lingerie|bra|undies|undress\w*|strip\w*)\b", ""),
    (r"ノーパン|履いてない|はいてない|穿いてない", "= not wearing any panties", "", r"\b(no|not|without|n't|bare|commando)\b|n't", ""),
    (r"ノーブラ", "ノーブラ = no bra", "", r"\bbra(less)?\b", ""),
    (r"脱(?:い|が|ぎ|ぐ|ご)", "脱ぐ = take off clothes, undress", r"\b(pull it out|escape|leave|get out of here)\b", r"\b(off|undress\w*|strip\w*|naked|remov\w+|out of|clothes|nude|bare)\b", ""),
    (r"抜いて(?=.{0,6}(?:服|シャツ|パンツ|ブラ|下着|スカート|靴))|(?:服|シャツ|パンツ|ブラ|下着|スカート).{0,4}抜い", "here 抜いて is misheard 脱いで = take it off", r"\bpull\w* (it )?out\b", "", ""),
    (r"(?<!ン)ピース", "ピース = make a peace sign", r"\b(piece|pieces|peek)\b", "", ""),
    (r"全裸|素っ裸|すっぽんぽん", "全裸 = completely naked", "", r"\b(naked|nude|bare|undress\w*|clothes)\b", ""),
    (r"股(?!間節)(?:開|広|を)|足(?:開|広|を開|を広)|脚(?:開|広|を開|を広)", "= spread your legs", r"\b(feet|foot|radio|taste)\b", r"\b(legs?|thighs?|spread|open|wider?)\b", ""),

    # --- the interview
    (r"経験人数", "経験人数 = how many people (she) has slept with", r"\b(experienced? (people|person|number)|work experience|number of experience\w*)\b", r"\b(how many|slept|been with|partners?|guys|men|people|number)\b", ""),
    (r"浮気", "浮気 = cheating", "", r"\b(cheat\w*|affair\w*|unfaithful|fool\w* around|other (men|man|guy|guys|women|woman)|on the side)\b", ""),
    (r"不倫", "不倫 = affair, cheating", "", r"\b(affair\w*|cheat\w*|adulter\w+|unfaithful|married)\b", ""),
    (r"セフレ", "セフレ = fuck buddy", r"\b(sefure|self)\b", r"\b(buddy|buddies|friends?|benefits|hookups?|casual|sex)\b", ""),
    (r"元カレ|元彼", "元カレ = ex-boyfriend", "", r"\b(ex|exes|ex-\w+|former|old boyfriend)\b", ""),
    (r"旦那", "旦那 = husband", r"\b(master|boyfriend|danna)\b", r"\b(husband\w*|hubby|he|him|his)\b", ""),
    (r"彼氏", "彼氏 = boyfriend", r"\bhusband\b", r"\b(boyfriend\w*|he|him|his|guy|dating|seeing|anyone|someone|single|one|ex)\b", ""),
    (r"彼女(?:さん)?(?:い(?:る|ない|ます)|いらっしゃ)", "彼女いる? = do you have a girlfriend?", "", r"\b(girlfriend|single|dating|seeing|one)\b", ""),
    (r"一人暮らし|独り暮らし", "一人暮らし = living alone", "", r"\b(alone|own|by (myself|yourself)|myself|yourself)\b", ""),
    (r"身長", "身長 = height", r"\b(growth|weight|body length)\b", r"\b(tall|height|taller|cm|centimet\w+|\d{3}|short|feet)\b", ""),
    (r"(?<!こういう)(?<!どういう)(?<!この)(?<!その)(?<!ああいう)スタイル(?!の(?:服|下着|パンツ))", "スタイル = figure, body", r"\bstyles?\b|\bstylish\b", "", ""),
    (r"緊張", "緊張 = nervous", r"\b(tension|stress\w*|tight)\b", r"\b(nervous\w*|tense|nerves|anxious|relax\w*|shy)\b", ""),
    (r"くすぐった", "くすぐったい = it tickles", "", r"\btickl\w+\b", ""),
    (r"恥ずかし|はずかし", "恥ずかしい = embarrassed, embarrassing", r"\b(shame on|disgrac\w+|shameful)\b", "", ""),
    (r"久しぶり|ご無沙汰|ごふさた|ごぶさた", "久しぶり / ご無沙汰 = it's been a while", "", r"\b(while|long|ages|time|since|again|years?|months?|weeks?|forever|haven't|rusty)\b", ""),
    (r"(?:何歳|おいくつ|お歳|年齢)", "= how old", r"\bhow many\b", r"\b(old|age|aged|year|years|young\w*|older|\d+)\b", ""),
    (r"(?:この|その|あの|女の|いい|エロい|可愛い|かわいい)子(?!供|ども|宮|育)", "この子 / 女の子 = girl", r"\b(kids?|child|children|baby|babies)\b", "", ""),
    (r"^(?:違う|違います|ちがう|違うよ|違うの)[、。!！]*$", "違う = no, that's not it", r"\bdifferent\b", "", ""),
    (r"^(?:へ[えぇー〜]+)[、。!！?？]*$", "へー = oh, really?", r"\b(hey|hi|hello|hehe)\b", "", ""),
    (r"^え[っー〜]*[、。!！?？]*$", "え? = huh?", r"^\W*E\W*$", "", ""),
    (r"恋人", "恋人 = lover, boyfriend / girlfriend", "", "", ""),
    (r"一目惚れ", "一目惚れ = love at first sight", "", "", ""),
    (r"童貞", "童貞 = virgin (a man)", "", r"\bvirgin\w*|first time|inexperienced", ""),
    (r"処女", "処女 = virgin", "", r"\bvirgin\w*|first time", ""),
    (r"風俗", "風俗 = the sex industry (brothel work)", r"\b(customs?|manners|culture|tradition\w*)\b", "", ""),
    (r"痴漢|チクワン", "痴漢 = groper, groping", r"\b(idiot|pervert\w* man|chikan|chikuwan)\b", "", ""),
    (r"土下座", "土下座 = get on your knees and bow", "", r"\b(knees?|bow\w*|kneel\w*|beg\w*|grovel\w*)\b", ""),
    (r"危険日", "危険日 = a fertile day", r"\bdangerous\b", "", ""),
    (r"安全日", "安全日 = a safe day (can't get pregnant)", "", "", ""),
    (r"孕(?:む|ま|ん)|妊娠", "孕む / 妊娠 = get pregnant", "", r"\b(pregnan\w+|knock\w* up|baby|expecting|conceiv\w+)\b", ""),
    (r"ハメ(?:撮|取)", "ハメ撮り = homemade sex tape", r"\bhandjob\b|\bhame\b", "", ""),

    # --- from the December 2026 reviews
    (r"(?:顔|お?腹|胸|おっぱい|背中|お尻|口)(?:の上)?[にはへ]?(?:今から)?出[すしせそ]", "= cum on / in the …", "", r"\b(cum|cumming|came|come|load|shoot)\b", "sex"),
    (r"(?:外|そと)に?出す(?:よ|から|ね)?[。]?$|^外出す", "外に出す = pull out and cum outside", r"\b(going? out|going outside|go outside)\b", "", ""),
    (r"^(?:来た|きた)+(?:よ)?[。!！]?$", "来た = it's here, here it comes", r"^I came\b", "", ""),
    (r"(?:良|よ|い)くない[?？]", "〜くない? asks for agreement = isn't it …?", r"\b(bad|not (very |really |so |that )?good|wrong)\b", "", ""),
    (r"じゃないと", "じゃないと = otherwise, unless", r"\bthat's why\b|^if not\b", "", ""),
    (r"別れ(?:て|た|る|よ|ちゃ)", "別れる = break up", r"\bdivorc", "", ""),
    (r"AV.{0,3}出(?:て|た|る|演)", "AVに出る = appear in porn", r"\b(coming|comes|came|is|it's) out\b", "", ""),
    (r"小冊|小作|子殺|個撮|固撮|子札|小さつ|こさつ|小説やって", "misheard 個撮 = a private amateur shoot", r"\b(booklet|research|cold-blooded|consideration|study|tenant|solid)\b", "", ""),
    (r"(?:滝|立ち|たち|タチ)バッ[クグ]|^バッグ", "立ちバック = standing doggy", r"\b(rain ?)?bags?\b|\bwaterfall\b", "", "sex"),
    (r"M字", "M字 = legs spread wide", r"\bmake an? M\b|\bM-shape", "", ""),
    (r"舐めて(?:ほしい|欲しい|もらいたい)", "= I want you to lick (my …)", r"\blick(ing)? your\b", "", ""),
    (r"好き(?:やろ|でしょ|だろ|なんでしょ|なんだろ)", "= you like it, don't you?", r"^I (really |just )?(love|like)\b", "", ""),
    (r"(?:わか|分か)る(?:でしょ|やろ|だろ)", "= you know, right?", r"^I (know|get|understand)\b", "", ""),
    (r"いらない(?:でしょ|よね|やろ)", "= you don't need it, do you?", r"\bI (don't|do not)\b", "", ""),
    (r"一昨日|おととい", "一昨日 = the day before yesterday", r"(?<!before )\byesterday\b", "", ""),
    (r"普通に", "普通に (slang) = just, really; often best left out", r"^(normally|normal|ordinary|just honestly)\b", "", ""),
    (r"久々|久しぶり", "= it's been a while (not the first time)", r"\bfirst time\b(?! in)", "", ""),
    (r"担当直|単刀直", "単刀直入に = I'll get straight to the point", r"\b(supervisor|manager|person in charge|direct(ly)?)\b", "", ""),
    (r"素人", "素人 = amateur (not a professional)", r"\bbeginners?\b", "", ""),
    (r"顔面(?:騎乗|騎|気|に乗)", "顔面騎乗 = sit on (his) face", "", r"\b(sit|sits|sitting|face)\b", ""),
    (r"[8八四4]つ(?:前|ん|ば)", "四つん這い = on all fours", r"\b(eight|four (before|in front)|front)\b", "", ""),
    (r"ワンピース", "ワンピース = dress", r"\bone[- ]piece\b", "", ""),
    (r"(?:エッチ|セックス)してほしい", "= I want you to have sex with me", r"\byou (just )?want me\b", "", ""),
    (r"(?:手すり|そこ|ここ|これ|足|脚)(?:を)?持って(?:て)?[。]?$", "〜持って = hold (it), an instruction", r"^(Holding|I've got|I have|I'm holding)\b", "", ""),
    (r"手(?:を)?(?:つい|付い)て", "手をついて = put your hands on it, lean on it", r"\bhands down\b", "", ""),
    (r"痛い[?？]", "痛い? = does it hurt?", r"\bmy\b", "", ""),
    (r"(?:寝っ?転がれ|横になれ|立て|座れ|起きれ|起き上がれ)る[?？]", "〜れる? = can you …?", r"\bcan I\b", "", ""),
    (r"出さないで", "出さないで = don't cum", r"\blet me\b|\byet\b|\bmake (me|you) cum\b", "", "sex"),
    (r"最悪", "最悪 = awful, the worst", r"\bworst[- ]case\b", "", ""),
    (r"(?<![気音娯快])楽(?:だ|や|な|です|[?？]|$)", "楽 = comfortable, easy", r"\bfun\b", "", ""),
    (r"迎えに", "迎えに = pick (someone) up", r"\b(greet|welcome)\w*\b", "", ""),
    (r"腹いせ", "腹いせ = out of spite, to get back at", "", r"\b(spite|revenge|back)\b", ""),
    (r"痩せた", "痩せた? = you've lost weight", "", "", "M"),
    (r"近いって", "近いって = you're too close!", r"\bclose enough\b", "", ""),
    (r"(?<![一-龥])[初大]感謝", "here 感謝 is misheard 顔射 = facial, cum on the face", r"\b(thanks?|gratitude|grateful)\b", "", ""),
    (r"ベラ(?!ベラ)", "misheard フェラ = blowjob", r"\bBella\b", "", ""),
    (r"力(?:を)?抜(?:いて|い)", "力抜いて = relax, loosen up", r"\b(ease off|let go|pull\w* out|power|strength)\b", "", ""),
    (r"(?:イジクリを?|いじくり|いじり|一時|尻)倒", "いじり倒す = tease (you) like crazy", r"\b(rear|come|cum|a moment|out of it|defeat\w*|knock\w*|ass)\b", "", ""),
    (r"(?:^|[、。?\s])(?:うそ|ウソ|嘘)[?？!！]", "嘘? = no way, really?", r"\b(lies?|lying)\b", "", ""),
    (r"(?:嬉|うれ)しい", "嬉しい = happy, glad", r"\b(excit\w*|true)\b", "", ""),
    (r"なくて(?:も)?(?:いい|大丈夫)(?:よ|です|から)", "〜なくていいよ = you don't have to", r"\bI (don't|do not) (have|need) to\b", "", ""),
    (r"おじさん", "おじさん said by the man = himself (\"I\", \"me\")", r"\bold (man|men|guy)\b|\buncle\b|\bmister\b|\bMr\b", "", "M"),
    (r"^(?:何か|なんか)?、?(?:恥ずかしい|緊張する|嬉しい)[。]?$", "her own feeling, a statement", r"\?$", "", ""),
    (r"身バレ", "身バレ = being recognised by people (she) knows", "", "", ""),
    (r"(?:片手|両手).{0,2}(?:で収まる|にな|を目指|以上|超え)", "片手 / 両手 = counting partners on one hand / needing both hands", "", "", ""),
    (r"(?:キレイ|きれい|綺麗)(?!に(?:して|する|しよ|なっ|な[るりれ]|洗|拭|舐))", "キレイ of her or her body = beautiful", r"\bclean\b", "", ""),
    (r"(?:一回|一旦|ちょっと)切って(?:も)?いい", "切る here = stop the camera", r"\bcut it\b", "", ""),
    (r"マーキング", "マーキング = leaving a mark (a hickey) on her", r"\bmarked up\b", "", ""),
    (r"まぶし|眩し", "まぶしい = it's too bright", r"\b(gorgeous|dazzling|brilliant)\b", "", ""),
    (r"この(?:間|前)の(?:セックス|エッチ)", "この間 = last time", r"\blast night\b", "", ""),
    (r"(?:前回|前|この間)より", "〜より = than last time", r"\blast time was\b", "", ""),
    (r"奨学金", "奨学金 = student loan", "", "", ""),
    (r"ピーマン", "ピーマン = green pepper", r"\beggplant\b", "", ""),
    (r"にんじん|人参", "にんじん = carrot", r"\beggplant\b", "", ""),
    (r"シャインマスコット|シャインマスカット", "シャインマスカット = Shine Muscat grapes", r"\bmascot\b", "", ""),
    (r"球技", "球技 = ball games", r"\bwatch\w*\b", "", ""),
    (r"中性|シリコン|豊胸", "豊胸 = breast implants", "", "", ""),
    (r"前に(?:お)?(?:尻|腰|足|体).{0,3}(?:持|出|来)", "ちょっと前に + body part = a bit forward", r"\b(ago|before|earlier)\b", "", ""),
    (r"チャック", "チャック = zipper", r"\b(crotch|chuck|check)\b", "", ""),
    (r"(?:足|脚)で(?:フォールド|ホールド)", "= lock your legs around (me)", r"\bfold\b", "", ""),
    (r"イケ(?:メン|てる)", "イケメン = hot guy", "", "", ""),
    (r"童顔", "童顔 = baby-faced", "", "", ""),

    # --- from the review of the Apple + Whisper subtitles (2026-12-21)
    (r"美尻|ビジリ|びじり", "美尻 = a nice ass", r"\b(pussy|cunt|vagina)\b", r"\b(ass|butt|bum|behind|booty)\b", ""),
    (r"乳輪|入輪|入林|にゅうりん|ニュウリン", "乳輪 = areola", r"\bnyurin\b", r"\b(areola\w*|nipples?)\b", ""),
    (r"生まれたまま", "生まれたままの姿 = stark naked", r"\bnatural self\b", "", ""),
    (r"立った(?:まま|ままで)", "立ったまま = standing up", r"\b(hard|erect|erection)\b", "", ""),
    (r"(?:汗|あせ)(?:を)?(?:かいて|かいた)|(?:^|[、。 ])(?:すごい|ちょっと)?(?:書|描)いて(?:る|ます)(?:ね)?[?？]?$", "here = sweating (汗かいてる)", r"\b(writ\w*|draw\w*)\b", "", "sex"),
    (r"^(?:もう)?(?:いく|イク|行く)[?？]$", "asking the other one: are you cumming?", r"^(Should|Can|May) I\b", "", "sex"),
    (r"(?:行く|イク|いく)気満々", "(you're) all set to cum", r"\bmake me\b", "", "sex"),
    (r"^出た(?:ね|よ|な)?[。!！]*$", "it came out (squirt or cum)", r"\b(you|I) came out\b", "", "sex"),
    (r"^(?:まあ、?)?なんて(?:いう|言う)の[?？]?$", "なんていうの = how should I put it (a filler)", r"\bname\b", "", ""),
    (r"(?:そう|だ|い|た)じゃない[?？]$", "〜じゃない? asks for agreement = isn't it …?", r"^I'm not\b", "", ""),
    (r"息子", "in sex 息子 = his cock", r"\bsons?\b", "", "sex"),
    (r"^どうしていい[?？]$", "misheard 出していい? = can I cum?", r"\bwhat should I do\b", "", "sex M"),
    (r"(?:蟻|アリ|あり)の(?:門|戸|と)渡り", "蟻の門渡り = the perineum", r"\b(ant|door|knocker)\b", "", ""),
    (r"乱(?:交|行)パーティ|らんこうパーティ", "乱交パーティー = orgy", "", r"\borg(y|ies)\b", ""),
    (r"(?:痴漢|チカン|チクワン)(?:に)?(?:合|会|遭|似合)", "痴漢に遭う = get groped", r"\b(suit|look good|match|meet)\b", "", ""),
    (r"手ぶら", "手ぶら = covering her breasts with her hands", r"\bempty[- ]handed\b", "", ""),
    (r"下も(?:行|脱|取)", "下も = the bottoms too (clothes)", r"\bdownstairs\b", "", ""),
    (r"手(?:を)?(?:とげ|どけ|退け)て", "手をどけて = move your hands away", r"\bup\b", "", ""),
    (r"(?:乳首|おっぱい|どこ|ここ|この辺).{0,2}感じ(?:る|ます)[?？]", "= is it sensitive there? / where are you most sensitive?", r"\bcan you feel\b|\bdo you feel it\b", "", ""),
    (r"(?:ちんちん|チンチン|ちんぽ|チンポ|チンコ|ちんこ)(?:を)?(?:きれい|綺麗|キレイ|舐め|しゃぶ|咥え|触っ)", "his request about his own cock = \"my cock\"", r"\byour (cock|dick|penis)\b", "", "M"),
    (r"(?:ちゃ|じゃ)(?:だめ|ダメ)(?:だよ|だ|よ)?[。!！]*$", "he tells her: don't …", r"^I (shouldn't|mustn't|can't)\b", "", "M"),
    (r"下着(?:姿)?になって", "下着になって = strip down to your underwear", r"\bbecome my underwear\b", r"\b(underwear|undress\w*|strip\w*|lingerie)\b", ""),
    (r"(?:一回|1回|いっかい|一度)(?:イ|い)った(?:ら|から)", "after (you) came once", r"\b(it's in|went in)\b", "", "sex"),
    (r"^(?:ママ|お母さん)[、。!！…]*$|^ママ(?:これ|それ|やば|気持)", "in sex this is a moan or misheard, never a mother", r"\b(mom|mommy|mama|mother|grandma|grandmother)\b", "", "sex"),
]

RULES = [(re.compile(ja), note, re.compile(bad, re.I) if bad else None, re.compile(need, re.I) if need else None, set(when.split()))
         for ja, note, bad, need, when in _RULES]

# words that mean a sex scene is going on (talking about sex in the interview needs several)
_SEX = re.compile(r"気持ちいい|イ[くっきか]|(?:あ|もう|だめ|ダメ)、?行[くっき]|まんこ|マンコ|ちん(?:ちん|こ|ぽ)|チン(?:チン|コ|ポ)|乳首|舐め|濡れ|"
                  r"入っ(?:て|た|ちゃ)|入れ(?:て|る|たい)|奥|もっと|激し|咥え|しゃぶ|中に出|出(?:そう|ちゃう|すよ)|クリ|おっぱい|おまんこ|"
                  r"突い|挿|腰|触っ|揉|感じ(?:る|て)|ダメ|だめ|やばい|すごい|気持ち|潮|フェラ|精子|バック|騎乗|正常位|四つん|ゴム|硬い|クンニ|手マン|電マ|ローター|脱い")


_PLAIN = re.compile(r"イ(?:く|っちゃ|きそう)|まんこ|マンコ|ちんちん|チンチン|ちん[こぽ]|チン[コポ]|中に出|中出し|舐めて|しゃぶ|咥え|濡れて|"
                    r"入れて|入って(?:る|き)|乳首|クリ(?:ト|[、。?？]|$)|脱いで|四つん|感じてる|気持ちいい[?？。]?$")


def sex_scene(lines, window=10, share=0.2):
    """For each line: is this the middle of sex (rather than the interview)?"""
    hit = [2 if _PLAIN.search(t) else 1 if _SEX.search(t) else 0 for t in lines]
    out = []
    for i in range(len(lines)):
        a, b = max(0, i - window), min(len(lines), i + window + 1)
        out.append(sum(hit[a:b]) >= max(4, share * (b - a)))
    return out


def _applies(when, sex, voice):
    if "sex" in when and not sex:
        return False
    if "M" in when and voice != "M":
        return False
    return not ("F" in when and voice != "F")


def rules_for(ja, sex=False, voice=""):
    return [r for r in RULES if _applies(r[4], sex, voice) and r[0].search(ja)]


def notes_for(ja, sex=False, voice=""):
    seen = []
    for r in rules_for(ja, sex, voice):
        if r[1] and r[1] not in seen:
            seen.append(r[1])
    return seen


# the speech recogniser making things up in a silence: textbook sentences, broken characters
_NOISE = re.compile(r"\ufffd|[가-힣\u0400-\u04ff]|[您怎樣们們吗嗎这]|我也|^[A-Za-z][A-Za-z' ]{2,20}[.!?]?$|^(?:メンバー|テロップ)[。]?$|(?:を確認して|も同様に)ください[。]?$|^(?:私|あなた)(?:は|が).*(?:私|あなた)(?:を|の|に).*(?:した|った|ます|です|ない)[。]?$|^[a-zA-Z]{1,2}[.]?$|^(?:早送り|お腹が空いたら.*)[。]?$")


def is_noise(ja):
    return bool(_NOISE.search(ja.strip()))


# Kansai dialect trips the model on negatives and on who 自分 is
_KANSAI = re.compile(r"やん(?!ちゃ)|やろ(?!う)|ねん(?!ね|ど|ま|れ)|[らかせけめえれへさわまた]へん(?![なにのか])|せんと|んとって|てもうた|ほんま|あかん|(?:^|[、。 ])ちゃう(?:[?？やでん]|$)")
KANSAI_NOTE = (" They speak Kansai dialect: 〜やん/〜やろ = isn't it, right?; 〜へん = not; 〜んとって = don't; "
               "〜てもうた = ended up doing; あかん = no good; ちゃう = no, wrong; 自分 said to the other person = you.")


def is_kansai(lines):
    return sum(1 for t in lines if _KANSAI.search(t)) >= max(8, 0.04 * len(lines))


_QUESTION = re.compile(r"[?？][」』)）]*$|(?:です|ます|でした|ました|ません|でしょう)か[。]?$")
_OWN = re.compile(r"俺|僕|私|自分|おじさん|うち|(?:て|で)も(?:いい|良い|大丈夫)|(?:ま)?しょうか|ようか|(?:ら|せ)せて|いただ(?:いて|け)|もら(?:って|え)|くれ|欲しい|ほしい|(?:たら|れば)(?:いい|良い)|っけ|かな|って言|小冊|個撮")
_PROHIBIT = re.compile(r"(?<!し)(?<!じゃ)(?<!てい)(?<!らい)[てで]?(?:しない|かない|らない|めない|さない|わない|けない|ちゃだめ|ちゃダメ|じゃだめ)で(?:ください|ね|よ)?[。!！]*$")
_YOU = re.compile(r"\b(you|your|yours|yourself|y'all|ya)\b", re.I)
_I = re.compile(r"\b(I|I'm|I've|I'll|I'd|me|my|mine|myself)\b")
_NOT = re.compile(r"\b(no|not|don't|never|stop|without|can't|won't|quit|cannot)\b|n't\b", re.I)


# whole lines that mean one thing only, for when the model insists on something else
FIXED = [(re.compile(a), b) for a, b in (
    (r"^(?:え[、。]?)?(?:うそ|ウソ|嘘)[?？!！]+$", "No way, really?"),
    (r"^(?:違う|違います|ちがう|違うよ|違うの)[、。!！]*$", "No, that's not it."),
    (r"^え[っー〜]*[?？]+$", "Huh?"),
    (r"^へ[えぇー〜]+[、。!！]*$", "Oh, really."),
    (r"^最悪[。!！]*$", "That's awful."),
    (r"^素人[。]?$", "An amateur."),
    (r"^ワンピース[。]?$", "A dress."),
    (r"^(?:来た|きた)[。!！]?$", "Here it is."),
    (r"^(?:早く)?(?:入れて|挿れて)(?:ください)?[。!！]?$", "Put it in."),
    (r"^入れたい[。!！]?$", "I want to put it in."),
    (r"^パンツ[。]?$", "Panties."),
    (r"^くすぐったい[。!！]?$", "It tickles."),
    (r"^(?:これ)?立ったまま(?:です|でする)?(?:か|[?？])[?？]?$", "Standing up?"),
    (r"^立ったまま[。]?$", "Standing up."),
)]

# one wrong word in an otherwise usable line: swapped without asking again
SWAPS = [(re.compile(a), re.compile(b, re.I), c) for a, b, c in (
    (r"ワンピース", r"\bone[- ]piece(?: dress)?\b", "dress"),
    (r"^(?!.*(?:俺|僕|おじさん)).*(?:パンツ|パンティ)", r"\b(?:pants|trousers)\b", "panties"),
    (r"(?<!こういう)(?<!どういう)(?<!この)(?<!その)(?<!ああいう)スタイル(?!の(?:服|下着|パンツ))", r"\bstyle\b", "figure"),
    (r"ローター", r"\b(?:rotor|router|rotator)\b", "vibrator"),
    (r"シャインマス", r"\bShin(?:e|ing) Mascot\b", "Shine Muscat"),
    (r"ゴム", r"\bgum\b", "condom"),
    (r"ベラ(?!ベラ)", r"\bBella\b", "blowjob"),
)]


def swap_words(ja, en):
    for jr, er, good in SWAPS:
        if jr.search(ja):
            en = er.sub(lambda m: good[0].upper() + good[1:] if m.group(0)[0].isupper() and m.start() == 0 else good, en)
    return en


def fixed(ja):
    return next((b for a, b in FIXED if a.search(ja.strip())), None)


def problems(ja, en, sex=False, voice=""):
    """Why this translation is certainly or very likely wrong: the notes to ask again with."""
    out = []
    for jr, note, bad, need, when in rules_for(ja, sex, voice):
        if (bad and bad.search(en)) or (need and not need.search(en)):
            out.append(note or "translate %s" % jr.search(ja).group(0))
    asks = bool(_QUESTION.search(ja))
    if voice == "M" and asks and not _OWN.search(ja) and _I.search(en) and not _YOU.search(en):
        out.append("the man asks the woman about herself: \"you\", not \"I\"")
    if asks and "?" not in en and len(ja) > 4:
        out.append("this line is a question")
    if _PROHIBIT.search(ja) and not _NOT.search(en):
        out.append("〜ないで = don't …")
    return out
