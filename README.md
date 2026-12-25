# tokenizer-1024

Önceden oluşturduğum kendi Türkçe metinlerimden 1024 tokenlik bir BPE tokenizer eğittim ve GPT-2'nin tokenizer'ıyla karşılaştırdım.

Tokenizer: https://huggingface.co/alpersahin13/tokenizer-1024

## Nasıl çalıştırılır

```
py -m pip install "tokenizers<1" huggingface_hub
py egit.py
```

`metin.txt` adlı bir metin dosyası gerekiyor. Ben ödevlerimden, projelerimden ve repo notlarımdan derlediğim 2.636 kelimelik metni kullandım. Dosya bende kalıyor.

## Sonuçlar

| Cümle | Benim (1024 token) | GPT-2 (50.257 token) |
|---|---|---|
| Bugün okula giderken arkadaşlarımla karşılaştım. | **20** | 26 |
| I met my friends while going to school today. | 29 | **10** |

İngilizce cümledeki "w" harfi eğitim metnimde olmadığı için `[UNK]` (bilinmeyen) çıktı. Bu yalnızca iki cümlelik bir deneme.

## Türkçe neden daha çok token yiyor?

Tokenizer genelde İngilizce kelimeleri tanıdığı için biz Türkçe bir kelime yazdığımız zaman yabancı kalıyor ve tabii ki de Türkçe alfabesinden gelen ş, ç, ğ, ı gibi harfler de onun için ekstra bir parçayı ifade ediyor. Aynı zamanda Türkçe sondan eklemeli bir dil. Sona farklı ekler ekleyerek anlamı farklı yerlere çekebiliyorsunuz. Bu yüzden bir kökün çok fazla farklı hali oluyor. Tokenizerde hepsini ezberleyemeyeceğinden köklere ve eklere bölüyor. Bu da dolaylı olarak daha çok token yemesine sebep oluyor.

## Ne öğrendim

Daha öncesinde Hugging Face hesabım yoktu. Bu görev dolayısıyla hesabımı açmış oldum. Token kavramı karşıma çok çıkıyordu. Ama nasıl çalıştığını öğrendim. Metni kelime kelime değil de parçalar halinde okuyormuş. Özellikle Türkçe bir metni eğittiğimiz için boyuttan çok hangi dilin kullanıldığı daha önemliymiş.

## Not

`tokenizers` kütüphanesinin 1.0.1 sürümünde eğitim kısmını (`trainers`) bulamadığımdan 1'den küçük bir sürüm kullandım.
