# 🏥 Sağlık Sigortası Prim Tahmin Sistemi (Regression)

Bu proje; yaş, BMI (Vücut Kitle İndeksi), sigara kullanımı ve bölge gibi faktörleri analiz ederek bireylerin ödeyeceği sağlık sigortası primlerini tahmin eden bir **Makine Öğrenmesi** uygulamasıdır.

## 🎯 Projenin Amacı
Sigorta şirketleri için risk bazlı fiyatlandırma modelleri oluşturmak ve bireylerin sağlık verilerine göre karşılaşabilecekleri maliyetleri şeffaf bir şekilde öngörebilmelerini sağlamaktır.

## 🧠 Teknik Detaylar
- **Algoritma:** Gradyan artırma yöntemi olan **XGBoost** kullanılarak karmaşık ve doğrusal olmayan ilişkiler modellenmiştir.
- **Özellik Mühendisliği (Feature Engineering):** - `bmi_age_smoker`: Yaş, kilo ve sigara kullanımının etkileşimini gösteren özel bir indeks oluşturulmuştur.
    - `obese_smoker`: Bilimsel olarak en yüksek riski temsil eden "obez ve sigara kullanan" bireyler için özel bir bayrak (flag) eklenmiştir.
- **Veri Ön İşleme:** Kategorik veriler (Bölge, Cinsiyet) sayısal forma dönüştürülmüş ve tüm veriler `StandardScaler` ile ölçeklendirilmiştir.



## 🛠️ Kullanılan Teknolojiler
- **Python:** Veri analizi ve modelleme.
- **XGBoost & Scikit-Learn:** Tahminleme ve ön işleme.
- **Streamlit:** Kullanıcının kendi bilgilerini girerek tahmini primi görebildiği interaktif web arayüzü.
- **Pickle:** Model ve yardımcı nesnelerin paketlenmesi.

## 🚀 Kurulum ve Çalıştırma

1. **Kütüphaneleri Yükleyin:**
   ```bash
   pip install -r Requirements.txt

2. **Uygulamayı Çalıştırın:**

    streamlit run app.py

## 📊 Önemli Bulgular
Yapılan analizlerde, sigorta primini etkileyen en kritik değişkenin sigara kullanımı olduğu, ardından BMI ve yaşın geldiği gözlemlenmiştir. Özellikle 30 üzeri BMI değerine sahip ve sigara içen bireylerde primlerin katlanarak arttığı model tarafından başarıyla öğrenilmiştir.

Not: Bu proje eğitim amaçlıdır ve gerçek tıbbi finansal tavsiye niteliği taşımaz.