"""DealCraft's privacy, support and terms texts (EN + TR) for the SefyStudio site. Imported by _build.py."""
EMAIL = "support@sefystudio.com"
UPDATED_EN = "December 23, 2026"
UPDATED_TR = "23 Aralık 2026"

PRIVACY_EN = f"""
<a class="btn ghost small lang" href="/dealcraft/tr/gizlilik.html">Türkçe</a>
<h1>Privacy Policy</h1>
<p class="meta">DealCraft · Last updated: {UPDATED_EN} · Developer and data controller: SefyStudio · Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>The short version</h2>
<p>You don't need an account, an email address or a phone number to play. Your progress stays on your iPhone. If you choose to join the optional leaderboard, we store the display name you pick and your chapter scores, and you can delete them in the app at any time. Players without the ad-free version see ads from Google AdMob. Payments are handled by Apple.</p>

<h2>1. Data that stays on your device</h2>
<p>Chapter progress, stars, medals, achievements, statistics for your technique report, and your language, sound and practice settings are stored only on your device. We cannot see them. Deleting the app deletes them.</p>

<h2>2. Online play</h2>
<p>When you are online, a chapter is played on our game server (Cloudflare Workers). The server sends the customer's lines and cards and keeps the game state in an encrypted token that your app holds; it does not ask for or store personal data. To stop the same finished game from being counted twice, we keep a one-way hash of finished game tokens. Like any website, our hosting provider Cloudflare, Inc. briefly processes your IP address to deliver the service and to protect it from abuse. Offline, chapters are played on your device and nothing is sent.</p>

<h2>3. Leaderboard (optional)</h2>
<p>If you join the leaderboard we process:</p>
<ul>
  <li>the <b>display name</b> you choose;</li>
  <li>a random <b>player id</b> and a secret key created on your device (we store only a hash of the key);</li>
  <li>the <b>score and stars</b> of chapters you finish online, with the time they were recorded.</li>
</ul>
<p><b>Why:</b> to show the leaderboard you asked to join. <b>Legal basis:</b> performance of the service you requested (GDPR Art. 6(1)(b); KVKK Art. 5(2)(c)). <b>Where:</b> Cloudflare's database (Cloudflare D1). <b>How long:</b> until you delete it, or one year after your last finished chapter, whichever comes first (inactive players are deleted automatically).</p>
<p><b>Delete:</b> in the app, open <i>Ranking → Leave the board, delete my data, start over</i>. Your name, scores and reports are deleted from our server immediately, and your progress on this device is reset. You can also email us.</p>
<p><b>Display names and reports.</b> Names are checked against a list of offensive words. Any player can report a name; a report stores the reported player id, the reporter's player id (or, for viewers who have not joined, a one-way hash of their IP address) and the time. A name reported by three different players is hidden. Reports are deleted with the reported or reporting player's data.</p>

<h2>4. Ads (Google AdMob)</h2>
<p>Players without the ad-free version see a rewarded video only when they choose to watch one (to remove a wrong card or to call a lost customer back) and an occasional full-screen ad between chapters, never during a chapter. Ads are served by Google AdMob (Google Ireland Limited / Google LLC). Google may collect and use your device's advertising identifier (IDFA), IP address, approximate location, ad interactions and diagnostic data to deliver, measure and, with your permission, personalise ads and to prevent fraud. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a> and <a href="https://policies.google.com/privacy">Google's Privacy Policy</a>.</p>
<p><b>Consent (EEA, UK, Switzerland).</b> Before ads load, Google's consent form (User Messaging Platform) asks for your choices. You can change them at any time from the game's menu: <i>Ad choices</i>.</p>
<p><b>Tracking permission.</b> iOS asks whether DealCraft may track you across other companies' apps and websites (App Tracking Transparency). If you decline, the advertising identifier is not shared and ads are not personalised. The game works the same either way. You can change this in iOS Settings → Privacy &amp; Security → Tracking. With the ad-free version, no ads are shown.</p>

<h2>5. Purchases (Apple)</h2>
<p>The ad-free version is a one-time in-app purchase handled entirely by Apple through the App Store (StoreKit). We never see your payment details or your Apple ID, and we run no purchase server: the game only learns on your device that it was bought, so it can switch ads off and restore the purchase on your other devices.</p>

<h2>6. Game Center</h2>
<p>If you are signed in to Game Center, your achievements and seller score are sent to Apple Game Center and shown according to your Game Center settings, under <a href="https://www.apple.com/legal/privacy/">Apple's Privacy Policy</a>. We don't receive your Game Center identity.</p>

<h2>7. Voice answers</h2>
<p>If you tap <i>Answer by voice</i>, iOS asks for microphone and speech recognition permission. Your speech is turned into text by Apple's speech recognition (on your iPhone when the device supports it, otherwise by Apple's servers under Apple's privacy policy) and the text is used only to pick the matching card on your device. We do not record, store or receive your voice or the text. You can always play by tapping the cards instead.</p>

<h2>8. International transfers</h2>
<p>Cloudflare and Google may process data outside your country, including in the United States. These providers use safeguards such as the EU Standard Contractual Clauses. For players in Türkiye, data is transferred abroad on the basis of these safeguards and, where required, your explicit consent given through the in-app permission and consent screens (KVKK Art. 9).</p>

<h2>9. Children</h2>
<p>DealCraft is a general-audience game and is not directed to children under 13. We do not knowingly collect personal data from children. If you believe a child has joined the leaderboard, contact us and we will delete it.</p>

<h2>10. Your rights</h2>
<p>Depending on where you live (for example under the GDPR, the UK GDPR, Türkiye's Law No. 6698 (KVKK) or US state laws such as the CCPA), you can ask to access, correct, delete or receive a copy of your data, object to or restrict processing, and withdraw consent. We do not sell or share personal data for money. Email <a href="mailto:{EMAIL}">{EMAIL}</a>; we answer within 30 days. You may also complain to your data protection authority (in Türkiye: Kişisel Verileri Koruma Kurumu).</p>

<h2>11. Changes</h2>
<p>If this policy changes, we will update the date above and, for important changes, tell you in the app.</p>
<p style="margin-top:26px"><a class="btn ghost small" href="support.html">Support</a> <a class="btn ghost small" href="terms.html">Terms of use</a> <a class="btn ghost small" href="./">DealCraft</a></p>
"""

PRIVACY_TR = f"""
<a class="btn ghost small lang" href="/dealcraft/privacy.html">English</a>
<h1>Gizlilik Politikası</h1>
<p class="meta">DealCraft · Son güncelleme: {UPDATED_TR} · Geliştirici ve veri sorumlusu: SefyStudio · İletişim: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Kısaca</h2>
<p>Oynamak için hesap, e-posta ya da telefon numarası gerekmez. İlerlemen iPhone'unda kalır. İsteğe bağlı sıralama tablosuna katılırsan seçtiğin görünen adı ve bölüm puanlarını saklarız; bunları uygulamadan istediğin an silebilirsin. Reklamsız sürümü almayan oyunculara Google AdMob reklamları gösterilir. Ödemeyi Apple alır.</p>

<h2>1. Cihazında kalan veriler</h2>
<p>Bölüm ilerlemen, yıldızların, madalyaların, başarımların, teknik karnen için istatistikler ve dil, ses, antrenman ayarların yalnızca cihazında saklanır. Biz göremeyiz. Uygulamayı silince bunlar da silinir.</p>

<h2>2. Çevrimiçi oyun</h2>
<p>İnternet varken bölümler oyun sunucumuzda (Cloudflare Workers) oynatılır. Sunucu müşterinin repliklerini ve kartları gönderir; oyun durumunu uygulamanda duran şifreli bir anahtarda tutar; kişisel veri istemez ve saklamaz. Aynı oyunun iki kez sayılmaması için biten oyun anahtarlarının tek yönlü özetini saklarız. Her web hizmetinde olduğu gibi, barındırma sağlayıcımız Cloudflare, Inc. hizmeti sunmak ve kötüye kullanımı önlemek için IP adresini kısa süreli işler. İnternetsiz oynandığında bölümler cihazında oynanır, hiçbir şey gönderilmez.</p>

<h2>3. Sıralama tablosu (isteğe bağlı)</h2>
<p>Sıralama tablosuna katılırsan şunları işleriz:</p>
<ul>
  <li>seçtiğin <b>görünen ad</b>;</li>
  <li>cihazında üretilen rastgele bir <b>oyuncu kimliği</b> ve gizli anahtar (anahtarın yalnızca özetini saklarız);</li>
  <li>çevrimiçi bitirdiğin bölümlerin <b>puan ve yıldızları</b> ve kayıt zamanı.</li>
</ul>
<p><b>Amaç:</b> katılmak istediğin tabloyu göstermek. <b>Hukuki sebep:</b> talep ettiğin hizmetin sunulması (KVKK m.5/2-c; GDPR m.6/1-b). <b>Nerede:</b> Cloudflare veritabanı (Cloudflare D1). <b>Ne kadar süre:</b> sen silene kadar ya da son bitirdiğin bölümden bir yıl sonrasına kadar, hangisi önce gelirse (etkin olmayan oyuncular kendiliğinden silinir).</p>
<p><b>Silme:</b> Uygulamada <i>Sıralama → Tablodan çık, verilerimi sil, baştan başla</i> düğmesine dokun. Adın, puanların ve bildirimlerin sunucudan hemen silinir; bu cihazdaki ilerlemen de sıfırlanır. Bize e-posta da yazabilirsin.</p>
<p><b>Görünen adlar ve bildirimler.</b> Adlar uygunsuz kelime listesiyle kontrol edilir. Her oyuncu bir adı bildirebilir; bildirim, bildirilen oyuncu kimliğini, bildirenin oyuncu kimliğini (tabloya katılmamış izleyiciler için IP adresinin tek yönlü özetini) ve zamanı saklar. Üç farklı oyuncu tarafından bildirilen ad gizlenir. Bildirimler, bildirilen ya da bildiren oyuncunun verileriyle birlikte silinir.</p>

<h2>4. Reklamlar (Google AdMob)</h2>
<p>Reklamsız sürümü olmayan oyunculara ödüllü video yalnızca kendileri seçtiğinde (bir yanlış kartı elemek ya da kaybettiği müşteriyi geri çağırmak için) ve bölümler arasında arada bir tam ekran reklam gösterilir; bölüm ortasında hiçbir zaman gösterilmez. Reklamları Google AdMob (Google Ireland Limited / Google LLC) sunar. Google; reklamları sunmak, ölçmek, iznin varsa kişiselleştirmek ve sahtekârlığı önlemek için cihazın reklam kimliğini (IDFA), IP adresini, yaklaşık konumunu, reklam etkileşimlerini ve teşhis verilerini toplayıp kullanabilir. Ayrıntı: <a href="https://policies.google.com/technologies/partner-sites">Google'ın, hizmetlerini kullanan uygulamalardan gelen bilgileri nasıl kullandığı</a> ve <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>.</p>
<p><b>Rıza (AEA, Birleşik Krallık, İsviçre).</b> Reklamlar yüklenmeden önce Google'ın rıza formu (User Messaging Platform) tercihlerini sorar. Tercihini istediğin an oyunun menüsündeki <i>Reklam tercihleri</i> bağlantısından değiştirebilirsin.</p>
<p><b>Takip izni.</b> iOS, DealCraft'ın seni diğer şirketlerin uygulama ve web sitelerinde takip edip edemeyeceğini sorar (App Tracking Transparency). İzin vermezsen reklam kimliği paylaşılmaz ve reklamlar kişiselleştirilmez. Oyun iki durumda da aynı çalışır. Bunu iOS Ayarlar → Gizlilik ve Güvenlik → Takip bölümünden değiştirebilirsin. Reklamsız sürümde reklam gösterilmez.</p>

<h2>5. Satın alma (Apple)</h2>
<p>Reklamsız sürüm, tamamen Apple'ın App Store (StoreKit) üzerinden aldığı tek seferlik bir uygulama içi satın almadır. Ödeme bilgilerini ve Apple kimliğini görmeyiz; satın alma sunucumuz da yoktur: oyun yalnızca cihazında satın alındığını öğrenir, böylece reklamları kapatır ve satın almanı diğer cihazlarında geri yükler.</p>

<h2>6. Game Center</h2>
<p>Game Center'a giriş yaptıysan başarımların ve satıcı puanın Apple Game Center'a gönderilir ve Game Center ayarlarına göre, <a href="https://www.apple.com/legal/privacy/">Apple Gizlilik Politikası</a> kapsamında gösterilir. Game Center kimliğin bize ulaşmaz.</p>

<h2>7. Sesli cevap</h2>
<p><i>Sesli cevap ver</i>'e dokunursan iOS mikrofon ve konuşma tanıma izni ister. Konuşman Apple'ın konuşma tanıma hizmetiyle yazıya çevrilir (cihaz destekliyorsa iPhone'unda, desteklemiyorsa Apple'ın gizlilik politikası kapsamında Apple sunucularında) ve metin yalnızca cihazında eşleşen kartı seçmek için kullanılır. Sesini ya da metni kaydetmeyiz, saklamayız, bize ulaşmaz. Her zaman kartlara dokunarak da oynayabilirsin.</p>

<h2>8. Yurt dışına aktarım</h2>
<p>Cloudflare ve Google verileri ABD dahil başka ülkelerde işleyebilir. Bu sağlayıcılar AB Standart Sözleşme Maddeleri gibi güvenceler kullanır. Türkiye'deki oyuncular için veriler bu güvencelere ve gerektiğinde uygulama içindeki izin ve rıza ekranlarıyla verdiğin açık rızaya dayanılarak yurt dışına aktarılır (KVKK m.9).</p>

<h2>9. Çocuklar</h2>
<p>DealCraft genel kitleye yönelik bir oyundur; 13 yaş altı çocuklara yönelik değildir. Bilerek çocuklardan kişisel veri toplamayız. Bir çocuğun sıralama tablosuna katıldığını düşünüyorsan bize yaz, sileriz.</p>

<h2>10. Hakların</h2>
<p>KVKK m.11 ve GDPR kapsamında verilerine erişme, düzeltilmesini, silinmesini ya da bir kopyasını isteme, işlemeye itiraz etme veya kısıtlanmasını isteme ve rızanı geri alma hakların vardır. Kişisel verileri para karşılığı satmayız ya da paylaşmayız. Taleplerin için <a href="mailto:{EMAIL}">{EMAIL}</a> adresine yaz; en geç 30 gün içinde cevaplarız. Kişisel Verileri Koruma Kurumu'na şikâyette de bulunabilirsin.</p>

<h2>11. Değişiklikler</h2>
<p>Bu politika değişirse yukarıdaki tarihi güncelleriz; önemli değişiklikleri uygulamada da bildiririz.</p>
<p style="margin-top:26px"><a class="btn ghost small" href="destek.html">Destek</a> <a class="btn ghost small" href="kosullar.html">Kullanım koşulları</a> <a class="btn ghost small" href="./">DealCraft</a></p>
"""

SUPPORT_EN = f"""
<a class="btn ghost small lang" href="/dealcraft/tr/destek.html">Türkçe</a>
<h1>Support</h1>
<p>Something not working, an idea, or a customer you loved? Email <a href="mailto:{EMAIL}">{EMAIL}</a> with your iPhone model, iOS version and, if it's about a chapter, its sector and number. A person who works on the game answers, usually within a day or two.</p>
<h2>How do I play?</h2>
<p>A customer sits across the table. Read their line, then throw one of the cards in your hand up onto the table before the clock runs out (or tap it, then <i>Play this card</i>). Tap a raised card again to read the full sentence. The best card uses the right sales technique for this customer at this moment; some cards are traps that sound right. Tap <i>Why?</i> after a move to see why it worked or not. Win the customer over and close the deal to finish the chapter. The rules are on one page: menu (top right) → <i>How to play</i>.</p>
<h2>Play without ads / restore my purchase</h2>
<p>All chapters are free. To remove ads, open the menu (top right) → <i>Play without ads / restore purchase</i>. On a new iPhone, tap <i>Restore purchase</i> with the Apple ID you bought it with. If you bought the earlier full version, you already have it.</p>
<h2>Refunds</h2>
<p>Purchases are handled by Apple: visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2>Ads and privacy choices</h2>
<p>In the EEA, UK and Switzerland, open the menu (top right) and tap <i>Ad choices</i>. Tracking permission can be changed in iOS Settings → Privacy &amp; Security → Tracking. The ad-free version has no ads.</p>
<h2>Leaderboard</h2>
<p>Joining is optional and only needs a display name. To report a name, tap <i>Report</i> next to it: it is hidden on your device at once and reviewed. To leave and delete your data, tap <i>Leave the board, delete my data, start over</i>.</p>
<h2>My progress is gone</h2>
<p>Progress is saved on your device. Deleting the app or clearing its data removes it. Your ad-free purchase is never lost: restore it with the same Apple ID.</p>
<p style="margin-top:26px"><a class="btn ghost small" href="privacy.html">Privacy Policy</a> <a class="btn ghost small" href="terms.html">Terms of use</a> <a class="btn ghost small" href="./">DealCraft</a></p>
"""

SUPPORT_TR = f"""
<a class="btn ghost small lang" href="/dealcraft/support.html">English</a>
<h1>Destek</h1>
<p>Bir şey çalışmıyor mu, bir fikrin mi var, ya da çok sevdiğin bir müşteri mi? <a href="mailto:{EMAIL}">{EMAIL}</a> adresine iPhone modelini, iOS sürümünü ve bir bölümle ilgiliyse sektörünü ve numarasını yaz. Oyunda çalışan biri, genellikle bir iki gün içinde cevaplar.</p>
<h2>Nasıl oynanır?</h2>
<p>Masanın karşısında bir müşteri oturur. Söylediğini oku, süre bitmeden elindeki kartlardan birini masaya fırlat (ya da dokunup <i>Bu kartı oyna</i>'ya bas). Tam cümleyi okumak için yükselen karta bir daha dokun. En iyi kart, bu müşteriye bu anda doğru satış tekniğini kullanır; bazı kartlar kulağa doğru gelen tuzaklardır. Hamlenden sonra <i>Neden?</i>'e dokunursan neden işe yaradığını ya da yaramadığını görürsün. Müşteriyi ikna edip satışı kapatınca bölüm biter. Kurallar tek sayfada: menü (sağ üst) → <i>Nasıl oynanır</i>.</p>
<h2>Reklamsız oynamak / satın alımı geri yüklemek</h2>
<p>Bütün bölümler ücretsiz. Reklamları kaldırmak için menüyü (sağ üst) aç, <i>Reklamsız oyna / satın alımı geri yükle</i>'ye dokun. Yeni bir iPhone'da, satın aldığın Apple kimliğiyle <i>Satın alımı geri yükle</i>'ye dokunman yeterli. Önceki tam sürümü aldıysan reklamsız sürüm zaten senin.</p>
<h2>İade</h2>
<p>Satın almaları Apple yönetir: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2>Reklam ve gizlilik tercihleri</h2>
<p>AEA, Birleşik Krallık ve İsviçre'de menüyü (sağ üst) aç, <i>Reklam tercihleri</i>'ne dokun. Takip izni iOS Ayarlar → Gizlilik ve Güvenlik → Takip bölümünden değiştirilebilir. Reklamsız sürümde reklam yoktur.</p>
<h2>Sıralama tablosu</h2>
<p>Katılmak isteğe bağlıdır; yalnızca bir görünen ad ister. Bir adı bildirmek için yanındaki <i>Bildir</i>'e dokun: ad cihazında hemen gizlenir ve incelenir. Tablodan çıkıp verilerini silmek için <i>Tablodan çık, verilerimi sil, baştan başla</i>'e dokun.</p>
<h2>İlerlemem kayboldu</h2>
<p>İlerleme cihazında saklanır. Uygulamayı silmek ya da verilerini temizlemek onu siler. Reklamsız sürüm satın alman kaybolmaz: aynı Apple kimliğiyle geri yükleyebilirsin.</p>
<p style="margin-top:26px"><a class="btn ghost small" href="gizlilik.html">Gizlilik Politikası</a> <a class="btn ghost small" href="kosullar.html">Kullanım koşulları</a> <a class="btn ghost small" href="./">DealCraft</a></p>
"""

TERMS_EN = f"""
<a class="btn ghost small lang" href="/dealcraft/tr/kosullar.html">Türkçe</a>
<h1>Terms of Use</h1>
<p class="meta">DealCraft · Last updated: {UPDATED_EN} · SefyStudio · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>License</h2>
<p>DealCraft is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard End User License Agreement</a>, together with these terms. If they conflict, Apple's agreement applies.</p>
<h2>Ad-free version</h2>
<p>All chapters are free and the game shows ads. The ad-free version is a one-time, non-consumable in-app purchase sold through the App Store. It removes ads on every device signed in with the same Apple ID. Earlier full-version purchases include it. Refunds are handled by Apple.</p>
<h2>Training, not advice</h2>
<p>DealCraft is a game for learning and practising sales techniques. The customers, products, prices and situations are fictional. Legal, tax, insurance and technical details are simplified for training and are not legal, financial or professional advice. In real deals, follow current law and qualified professionals.</p>
<h2>Leaderboard conduct</h2>
<p>Choose a display name that is not offensive, does not impersonate anyone and contains no personal data of others. We may hide or remove names and results that break these rules or that were obtained by cheating.</p>
<h2>Availability</h2>
<p>We work to keep online play and the leaderboard running but cannot promise they will always be available. The game can always be played offline.</p>
<h2>Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p style="margin-top:26px"><a class="btn ghost small" href="privacy.html">Privacy Policy</a> <a class="btn ghost small" href="support.html">Support</a> <a class="btn ghost small" href="./">DealCraft</a></p>
"""

TERMS_TR = f"""
<a class="btn ghost small lang" href="/dealcraft/terms.html">English</a>
<h1>Kullanım Koşulları</h1>
<p class="meta">DealCraft · Son güncelleme: {UPDATED_TR} · SefyStudio · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>Lisans</h2>
<p>DealCraft sana Apple'ın <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standart Son Kullanıcı Lisans Sözleşmesi</a> ve bu koşullar kapsamında lisanslanır. Çelişki olursa Apple'ın sözleşmesi geçerlidir.</p>
<h2>Reklamsız sürüm</h2>
<p>Bütün bölümler ücretsizdir ve oyunda reklam gösterilir. Reklamsız sürüm, App Store üzerinden satılan tek seferlik, tükenmeyen bir uygulama içi satın almadır. Reklamları aynı Apple kimliğiyle giriş yapılmış bütün cihazlarda kaldırır. Önceki tam sürüm satın almaları bunu da kapsar. İadeleri Apple yönetir.</p>
<h2>Eğitimdir, tavsiye değildir</h2>
<p>DealCraft, satış tekniklerini öğrenmek ve denemek için bir oyundur. Müşteriler, ürünler, fiyatlar ve durumlar kurgudur. Yasal, vergi, sigorta ve teknik ayrıntılar eğitim için sadeleştirilmiştir; hukuki, mali ya da mesleki tavsiye değildir. Gerçek işlemlerde güncel mevzuatı ve yetkili uzmanları esas al.</p>
<h2>Sıralama tablosu kuralları</h2>
<p>Uygunsuz olmayan, kimseyi taklit etmeyen ve başkalarının kişisel verisini içermeyen bir görünen ad seç. Bu kurallara uymayan ya da hileyle elde edilen ad ve sonuçları gizleyebilir veya kaldırabiliriz.</p>
<h2>Erişilebilirlik</h2>
<p>Çevrimiçi oyunun ve sıralama tablosunun çalışır kalması için çalışırız, ancak her zaman erişilebilir olacaklarını garanti edemeyiz. Oyun her zaman internetsiz oynanabilir.</p>
<h2>İletişim</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p style="margin-top:26px"><a class="btn ghost small" href="gizlilik.html">Gizlilik Politikası</a> <a class="btn ghost small" href="destek.html">Destek</a> <a class="btn ghost small" href="./">DealCraft</a></p>
"""


