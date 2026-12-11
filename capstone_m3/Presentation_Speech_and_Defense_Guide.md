# Slaydlar Üçün Təqdimat Nitqi (12–15 Dəqiqə)
**Mövzu:** SQL İnyeksiyasının Anatomiyası, Real Case-Study Təhlili və Capstone Layihələrə Tətbiqi  
**Komanda:** Kərim Həsənov (Slayd 1–5, 10) & Əli Əliyev (Slayd 1, 6–10)  
**Slayd Faylı:** [`SQLi_Anatomy_Capstone_Presentation.pptx`](file:///c:/Users/AliAL/OneDrive/Desktop/Commerce/capstone_m3/SQLi_Anatomy_Capstone_Presentation.pptx)

---

## SLAYD 1 — Titul və Giriş (00:00 – 01:00)

**Kərim Həsənov:**  
> "Salam, hörmətli müəllim və tələbə yoldaşlarımız. Bu gün mən Kərim Həsənov və komanda yoldaşım Əli Əliyev, Verilənlər Bazasının İdarəetmə Sistemləri fənni üzrə tədqiqat işimizi təqdim edirik. Mövzumuz: *'SQL İnyeksiyasının Anatomiyası, Real Case-Study Təhlili və Capstone Layihələrə Tətbiqi'*.  
> Tədqiqatda real hadisə kimi tarixə düşmüş **Sony Pictures Entertainment (2011)** hücumunu seçmişik."

**Əli Əliyev:**  
> "Çıxışımız iki əsas hissədən ibarətdir: əvvəlcə Kərim SQL inyeksiyasının verilənlər bazası mühərrikində necə yarandığını və Sony hadisəsinin kök səbəblərini izah edəcək. Daha sonra mən bu boşluqların bizim öz **Commerce Onlayn Açıq-Artırma** layihəmizdə (PostgreSQL 18 + Django) necə yarana biləcəyini və tətbiq etdiyimiz çoxqatlı müdafiə sistemini nümayiş etdirəcəyəm. Sözü Kərimə verirəm."

---

## SLAYD 2 — SQL İnyeksiyasının Mexanizmi (AST) və Təsnifatı (01:00 – 02:30)

**Kərim Həsənov:** *(Yuxarıdakı axın diaqramını göstərərək)*  
> "SQL inyeksiyasını başa düşmək üçün əvvəlcə sorğunun verilənlər bazası mühərrikində hansı mərhələlərdən keçdiyinə baxaq.  
> Tətbiqdən bazaya sorğu gələndə ilk olaraq **SQL Parser** işə düşür və sorğunun sintaktik strukturunu — yəni **Abstrakt Sintaksis Ağacını (AST)** qurur. Normalda istifadəçinin yazdığı mətn sadəcə dəyər (*literal data*) olmalıdır. Lakin tərtibatçı istifadəçi girişini sətir birləşdirməsi (*string concatenation*) ilə birbaşa SQL-ə qoşduqda, hücumçunun yazdığı tək dırnaq (`'`) və `OR 1=1 --` kimi ifadələr parser tərəfindən kodun bir hissəsi kimi oxunur. Nəticədə **AST strukturu ələ keçirilir** (*AST Hijacking*), Query Optimizer həmin zərərli planı optimallaşdırır və baza icazəsiz məlumatları qaytarır.  
>
> *(Aşağıdakı cədvələ işarə edərək)*  
> OWASP və CWE-89 standartlarına görə SQL inyeksiyası 3 əsas kateqoriyaya bölünür:  
> 1. **In-band SQLi:** Ən sürətli növdür, nəticə eyni HTTP kanalından gəlir — *Error-based* (baza xətalarından sxem oxumaq) və *UNION-based* (başqa cədvəlləri nəticəyə birləşdirmək).  
> 2. **Inferential / Blind SQLi:** Ekrana heç bir xəta çıxmadıqda istifadə olunur — *Boolean-based* (Doğru/Yanlış cavab fərqi) və *Time-based* (PostgreSQL-də `pg_sleep(5)` ilə cavab vaxtını ölçərək məlumatı simvol-simvol tapmaq).  
> 3. **Out-of-band SQLi:** Baza birbaşa cavab verə bilmədikdə DNS və ya HTTP sorğuları ilə məlumatı kənar serverə ötürmək."

---

## SLAYD 3 — İkinci Dərəcəli SQLi və Müdafiə Mexanizmləri (02:30 – 04:00)

**Kərim Həsənov:** *(Yuxarıdakı 3-addımlı zaman xəttini göstərərək)*  
> "Klassik inyeksiyadan daha təhlükəli olan növ **İkinci Dərəcəli SQL İnyeksiyasıdır (Second-Order SQLi)**. Burada hücum 2 mərhələdə baş verir:  
> - **1-ci mərhələdə** hücumçu zərərli payload-u (məsələn, `admin'--`) sistemə daxil edir və bu mətn tamamilə təhlükəsiz `INSERT` sorğusu ilə bazada saxlanılır. Veb Tətbiq Firewall-u (WAF) burada heç bir təhlükə görmür.  
> - **2-ci mərhələdə** başqa bir modul — məsələn, hesabat generasiyası və ya şifrə yeniləmə funksiyası həmin mətni bazadan oxuyur. Tərtibatçı 'bu məlumat onsuz da öz bazamızdan gəlir, etibarlıdır' deyə düşünüb onu dinamik SQL-ə qoşur və inyeksiya məhz bu zaman partlayır.  
>
> *(Aşağıdakı iki karta işarə edərək)*  
> Ən güclü müdafiə **Prepared Statements (Parametrli sorğular)** mexanizmidir. Burada SQL Parser şablonu (`WHERE title ILIKE $1`) əvvəlcədən təhlil edib AST-ni dondurur. İstifadəçi girişi ayrıca protokol səviyyəsində göndərilir və nə yazılırsa yazılsın yalnız mətn dəyəri kimi qəbul edilir.  
> Lakin parametrli sorğuların yetmədiyi bir hal var: SQL standartına görə sütun adları, cədvəl adları və `ORDER BY` istiqamətləri (`ASC/DESC`) `$1` parametri ilə verilə **bilməz**. Bunun üçün **Strict Whitelisting (Ağ Siyahı)** tətbiq olunur — yalnız əvvəlcədən təsdiqlənmiş sütun lüğəti qəbul edilir, kənar girişlər isə standart təhlükəsiz dəyərə qaytarılır."

---

## SLAYD 4 — Case Study: Sony Pictures Entertainment — LulzSec (2011) (04:00 – 05:30)

**Kərim Həsənov:** *(Yuxarıdakı 4 böyük rəqəmə diqqət çəkərək)*  
> "İndi isə real dünya hadisəsinə — **2011-ci il Sony Pictures Entertainment** hücumuna baxaq. Ekranda gördüyünüz rəqəmlər miqyası açıq göstərir: **1 milyondan çox** istifadəçi hesabı sızdırıldı, Sony **171 milyon dollardan çox** birbaşa ziyana düşdü və bütün bunlar sadə bir **UNION SELECT** inyeksiyası ilə baş verdi.  
>
> *(Soldakı terminal qutusuna baxaraq)*  
> LulzSec qruplaşması heç bir mürəkkəb Zero-day boşluğu tapmadı. Sadəcə `sonypictures.com` saytının ictimai müsabiqə formasında yoxlanılmamış URL parametrini (`id`) istismar etdi. Əvvəlcə `information_schema.columns` üzərindən bazanın bütün cədvəl və sütun xəritəsini çıxardılar, ardınca isə `UNION SELECT id, email, password, dob FROM users --` sorğusu ilə bütün istifadəçi bazasını saniyələr içində çəkdilər.  
>
> *(Sağdakı qüsurlara işarə edərək)*  
> Hadisəni skandala çevirən 3 fundamental baza səhvi var idi:  
> 1. Parollar heç bir heşləmə olmadan **0% şifrələmə ilə — açıq mətn (plain-text)** saxlanılmışdı.  
> 2. İctimai formanın baza hesabı korporativ `users` cədvəlini oxuya bilirdi.  
> 3. Tətbiqdəki bir boşluğun qarşısını kəsəcək baza səviyyəli heç bir müdafiə qatı (Defense-in-Depth) yox idi."

---

## SLAYD 5 — Kök Səbəb Təhlili və PostgreSQL Həlləri (05:30 – 07:00)

**Kərim Həsənov:** *(Soldan sağa oxları izləyərək)*  
> "Sony hadisəsinin 3 kök səbəbini birbaşa **PostgreSQL 18** mühitindəki konkret həllərlə qarşılaşdırdıq:  
> 1. **Tətbiq Kodu səhvi** — yəni sətir birləşdirməsi: PostgreSQL-də bütün sorğular `$1, $2` parametrləri və ya ORM ilə yazılmalı, ID sahələri ciddi tip yoxlanışından keçməlidir.  
> 2. **Baza Dizaynı səhvi** — açıq mətn parollar: Güclü duzlanmış heşləmə (PBKDF2 / Argon2) məcburi olmalı, üstəlik **Column-Level Grant** ilə veb tətbiqinin `password` sütununu kütləvi oxuması məhdudlaşdırılmalıdır.  
> 3. **İcazə Arxitekturası səhvi** — yüksək imtiyazlı hesab: Tətbiq üçün ayrıca məhdud rol yaradılmalı, `pg_catalog.pg_shadow` və DDL (`DROP/TRUNCATE`) icazələri tamamilə `REVOKE` edilməlidir.  
>
> İndi bu dərsləri öz **Commerce** hərrac layihəmizə necə tətbiq etdiyimizi göstərmək üçün sözü Əliyə verirəm."

---

## SLAYD 6 — Commerce Layihəmizdə Risk Xəritəsi (07:00 – 08:30)

**Əli Əliyev:** *(3 risk kartını ardıcıl izah edərək)*  
> "Təşəkkürlər, Kərim. Biz tədqiqatdan əldə etdiyimiz bilikləri öz semestr layihəmizin — **Commerce Onlayn Açıq-Artırma Sisteminin** real PostgreSQL cədvəlləri üzərində tətbiq etdik və ən kritik 3 əməliyyatın Risk Xəritəsini çıxardıq:  
> 1. **Məhsul Axtarışı və Filtrləmə (`auctions_listing`):** İstifadəçi `title`, `category` və ya `order_by` sahəsinə daxilolma verir. Əgər bura zəif yazılsa, eynilə Sony Pictures ssenarisindəki kimi `UNION SELECT` ilə `auctions_user` cədvəlindən bütün istifadəçi parolları və `deposit_balance` (depozit balansları) sızdırıla bilər.  
> 2. **Giriş və Autentifikasiya (`auctions_user`):** `username` və `password` yoxlanışında `' OR 1=1 --` inyeksiyası ilə ADMIN və ya SELLER hesablarını ələ keçirib hərracları ləğv etmək riski var.  
> 3. **Təklif, Avto-Təklif və Pul Kisəsi (`auctions_bid`, `auctions_autobid`, `auctions_wallettransaction`):** Burada İkinci dərəcəli SQLi vasitəsilə rəqiblərin gizli maksimum avto-təkliflərini (`max_amount`) oxumaq və maliyyə balansını manipulyasiya etmək təhlükəsi yaranır."

---

## SLAYD 7 — Hücum və Müdafiə Modelləşdirməsi: "Əvvəl vs Sonra" (08:30 – 10:30)

**Əli Əliyev:** *(Soldakı qırmızı, sonra sağdakı yaşıl IDE pəncərəsini göstərərək)*  
> "Bunu layihəmizin real cədvəlləri üzərində *'Əvvəl vs Sonra'* şəklində modelləşdirdik.  
>
> **Solda (ƏVVƏL):** Təsəvvür edin ki, məhsul axtarışında `SELECT id, title, starting_bid FROM auctions_listing WHERE title LIKE '%{q}%'` şəklində sətir birləşdirməsi istifadə olunub. Hücumçu axtarış qutusuna Sony modelindəki bu payload-u yazır:  
> `' UNION SELECT id, username || ' | ' || password, deposit_balance FROM auctions_user --`  
> Nəticədə saytın məhsul vitrinində telefon və ya avtomobil əvəzinə bütün qeydiyyatlı istifadəçilərin şifrə heşləri və balansları ekrana çıxır!  
>
> **Sağda (SONRA — Bizim real müdafiəmiz):**  
> 1. Axtarışda **Django ORM** (`Listing.objects.filter(is_active=True, title__icontains=q)`) istifadə edirik. Bu, PostgreSQL-ə avtomatik `%s` parametrli sorğu kimi gedir və AST strukturunu qoruyur.  
> 2. Dinamik `ORDER BY` üçün isə **Strict Whitelisting** lüğəti (`ALLOWED_SORTS = {'price': 'starting_bid', 'date': 'created_at', 'end': 'end_time', 'title': 'title'}`) tətbiq etmişik. Hücumçu `price; DROP TABLE auctions_bid;--` göndərsə belə, lüğətdə olmadığı üçün sistem avtomatik təhlükəsiz `created_at` sıralamasına düşür və hücum tam bloklanır."

---

## SLAYD 8 — PostgreSQL 18 Səviyyəsində Least Privilege (10:30 – 12:00)

**Əli Əliyev:** *(Soldakı `hardening.sql` koduna və sağdakı icazə cədvəlinə işarə edərək)*  
> "Biz müdafiəni təkcə Python kodunda saxlamadıq — verilənlər bazasını sonuncu qala kimi möhkəmləndirdik. `capstone_m3/hardening.sql` skriptimizdə **Ən Az Səlahiyyət Prinsipini (Least Privilege)** tətbiq etdik:  
> - Tətbiq heç vaxt `postgres` (superuser) ilə qoşulmur — xüsusi **`auction_app_user`** rolu yaradılıb.  
> - `PUBLIC` üzərindən `CREATE` və bazaya ixtiyari girişlər `REVOKE` edilib.  
> - Sağdakı cədvəldə müqayisə aydın görünür: `auction_app_user` yalnız lazımi cədvəllərdə `SELECT, INSERT, UPDATE` edə bilər. `DROP`, `TRUNCATE`, `ALTER` qətiyyən **bloklanıb**.  
> - `auctions_user` cədvəlində **Sütun Səviyyəli İcazə** tətbiq etdik — tətbiq `deposit_balance` və `username` oxuya bilər, amma `password` sütununu kütləvi oxuya bilməz.  
> - Həmçinin `pg_catalog.pg_shadow` və `pg_authid` cədvəllərinə giriş ləğv edilib. Yəni tətbiqdə sabah səhv olsa belə, baza özünü `permission denied` xətası ilə qoruyur."

---

## SLAYD 9 — Row-Level Security (RLS), View və AI Şəffaflığı (12:00 – 13:30)

**Əli Əliyev:** *(Soldakı RLS kodu və sağdakı AI bəyannaməsinə baxaraq)*  
> "Ən yüksək izolyasiya qatı olaraq **Row-Level Security (RLS)** və **Təhlükəsiz View** qurduq:  
> - `auctions_wallettransaction` və `auctions_autobid` cədvəllərində RLS aktivdir və tətbiq roluna `NOBYPASSRLS` verilib. Siyasətə görə, PostgreSQL mühərriki yalnız cari sessiyanın `app.current_user_id` dəyərinə uyğun sətirləri qaytarır. Hücumçu `SELECT * FROM auctions_wallettransaction` icra etsə belə, başqa istifadəçilərin maliyyə əməliyyatlarını fiziki olaraq görə bilməz.  
> - **`public_active_listings_view`** vasitəsilə ictimai səhifələr satıcıların yalnız istifadəçi adını və reytinqini görür; telefon nömrəsi, FIN kod və ünvanlar SQL qatında gizlədilir.  
>
> **AI Şəffaflıq Bəyannaməsi:**  
> Tapşırığın şərtinə uyğun olaraq açıq bəyan edirik ki, tədqiqat materiallarının sistemləşdirilməsi və kodların yoxlanılmasında süni intellekt alətlərindən köməkçi kimi istifadə olunmuşdur. Təqdim edilən bütün payload-lar (`sqli_demo.py`) və `hardening.sql` skriptləri komandamız tərəfindən yerli **PostgreSQL 18** və **Commerce** layihəsində canlı icra edilib test olunmuşdur."

---

## SLAYD 10 — Yekun və Sual-Cavab (13:30 – 14:00)

**Kərim Həsənov:**  
> "Yekun olaraq vurğulamaq istəyirik ki, müasir informasiya sistemlərində təhlükəsizlik tək bir qatla təmin olunmur. Həqiqi müdafiə **Defense-in-Depth** — yəni parametrləşdirilmiş sorğular, Whitelisting, PostgreSQL Least Privilege və Row-Level Security-nin birgə tətbiqi ilə mümkündür."

**Əli Əliyev:**  
> "Diqqətiniz üçün təşəkkür edirik! İstinadlarımız slaydda qeyd olunub. İndi 3 dəqiqəlik sual-cavab sessiyasına və istəsəniz saytımızın canlı nümayişinə hazırıq!"
