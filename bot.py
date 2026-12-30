
import discord
from discord.ext import commands
import random

# Bot izinleri
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


# Bot çalıştığında
@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık!')
    print('EcoBot çevreyi korumaya hazır! 🌍')


# Merhaba komutu
@bot.command()
async def hello(ctx):
    await ctx.send(
        f'Merhaba! Ben {bot.user}. '
        'Çevreyi korumak için sana yardımcı olabilirim! 🌱'
    )


# Botun yardım menüsü
@bot.command()
async def yardim(ctx):
    mesaj = """
🌍 **EcoBot Komutları**

🌱 `$hello` - Bot ile tanış.
♻️ `$ayristir eşya` - Atığın nasıl ayrıştırılacağını öğren.
⏳ `$sure eşya` - Atığın doğada ne kadar sürede yok olduğunu öğren.
🎨 `$fikir` - Plastik atıklarla yapılabilecek el işi fikirleri al.
🌿 `$ipucu` - Çevre dostu yaşam önerisi al.
"""
    await ctx.send(mesaj)


# Atık ayrıştırma bilgileri
atiklar = {
    "plastik şişe": "♻️ Plastik geri dönüşüm kutusuna atılabilir. Önce boşaltıp mümkünse temizlemelisin.",
    "cam şişe": "🟢 Cam geri dönüşüm kutusuna atılabilir.",
    "kağıt": "📄 Temiz ve kuru kağıtlar kağıt geri dönüşüm kutusuna atılabilir.",
    "karton": "📦 Temiz kartonları kağıt-karton geri dönüşüm kutusuna atabilirsin.",
    "pil": "🔋 Piller normal çöpe atılmamalıdır. Atık pil toplama kutularına bırakılmalıdır.",
    "yemek atığı": "🍎 Yemek atıkları organik atık olarak ayrılabilir. Uygun koşullarda kompost yapılabilir.",
    "metal kutu": "🥫 Boş metal içecek ve konserve kutuları metal ambalaj geri dönüşümüne uygundur.",
    "kıyafet": "👕 Kullanılabilir kıyafetleri bağışlayabilir, tekstil atıklarını tekstil toplama noktalarına bırakabilirsin.",
    "ampul": "💡 Ampul türüne göre özel atık toplama noktalarına bırakılmalıdır. Normal cam kutusuna atma."
}


@bot.command()
async def ayristir(ctx, *, esya=None):
    if esya is None:
        await ctx.send("Lütfen bir eşya adı yaz! Örnek: `$ayristir plastik şişe`")
        return

    esya = esya.lower().strip()

    if esya in atiklar:
        await ctx.send(atiklar[esya])
    else:
        await ctx.send(
            "Bu eşya hakkında henüz bilgim yok. "
            "Yerel belediyenin atık ayrıştırma kurallarını kontrol edebilirsin. 🌍"
        )


# Atıkların doğada ayrışma süreleri
ayrisma_sureleri = {
    "plastik şişe": "Yaklaşık 450 yıl veya daha uzun.",
    "cam şişe": "Yaklaşık 1 milyon yıl veya daha uzun; camın doğada tamamen yok olması çok uzun sürer.",
    "kağıt": "Yaklaşık 2-6 ay.",
    "karton": "Yaklaşık 2 ay.",
    "alüminyum kutu": "Yaklaşık 200 yıl.",
    "plastik poşet": "Yaklaşık 10-20 yıl veya daha uzun.",
    "izmarit": "Yaklaşık 1-10 yıl.",
    "elma": "Yaklaşık 1-2 ay."
}


@bot.command()
async def sure(ctx, *, esya=None):
    if esya is None:
        await ctx.send("Lütfen bir eşya adı yaz! Örnek: `$sure plastik şişe`")
        return

    esya = esya.lower().strip()

    if esya in ayrisma_sureleri:
        await ctx.send(
            f"⏳ **{esya.title()} doğada ne kadar sürede ayrışır?**\n"
            f"{ayrisma_sureleri[esya]}\n\n"
            "Bu süreler yaklaşık değerlerdir. "
            "Çevresel koşullara göre değişebilir. 🌱"
        )
    else:
        await ctx.send("Bu eşya için henüz ayrışma süresi bilgim bulunmuyor.")


# Plastik atıklarla yapılabilecek el işi fikirleri
el_isi_fikirleri = [
    "🥤 Plastik şişelerden saksı yapabilirsin!",
    "🖍️ Plastik kapaklarla renkli mozaik tablolar oluşturabilirsin!",
    "🌸 Plastik şişelerden dekoratif çiçekler yapabilirsin!",
    "🐦 Plastik şişelerden kuş yemliği tasarlayabilirsin!",
    "✏️ Plastik şişelerin alt kısımlarından kalemlik yapabilirsin!",
    "💡 Plastik ambalajları kullanarak dekoratif süsler hazırlayabilirsin!"
]


@bot.command()
async def fikir(ctx):
    fikir = random.choice(el_isi_fikirleri)
    await ctx.send(
        f"🎨 **Bugünün geri dönüşüm projesi:**\n\n{fikir}\n\n"
        "Atıkları değerlendir, doğayı koru! 🌍"
    )


# Çevre dostu yaşam önerileri
cevre_ipuclari = [
    "🚰 Dişlerini fırçalarken musluğu kapat. Su tasarrufu yap!",
    "🛍️ Alışverişe giderken bez çanta kullan.",
    "💡 Kullanmadığın ışıkları kapat.",
    "♻️ Atıklarını türlerine göre ayır.",
    "🚲 Kısa mesafelerde yürümeyi veya bisiklete binmeyi tercih et.",
    "🥤 Tek kullanımlık plastikler yerine yeniden kullanılabilir ürünler kullan.",
    "🌳 Ağaçları ve doğal yaşam alanlarını koru!"
]


@bot.command()
async def ipucu(ctx):
    ipucu = random.choice(cevre_ipuclari)
    await ctx.send(
        f"🌿 **Günün çevre dostu önerisi:**\n\n{ipucu}"
    )


# Botu çalıştır
bot.run("BOT_TOKENİNİ_BURAYA_YAZ")
