import streamlit as st
import google.generativeai as genai
from duckduckgo_search import DDGS

# 1. API Ayarı (Buraya kendi Gemini API anahtarını yapıştır)
genai.configure(api_key="AIzaSyAf7jRR8lK5BlQkPSFceHjrJfYrTR3gmyg")
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. Web Arayüzü Tasarımı
st.set_page_config(page_title="Savunma Sanayii Ajanı", page_icon="🛡️")
st.title("🛡️ Savunma Sanayii Bilgi Ajanı")
st.write("Uçak, radar, füze, gemi veya filo adını yazın, sistem interneti tarayıp size bir bilgi kartı sunsun.")

# Kullanıcıdan arama terimini al
query = st.text_input("Araştırılacak Unsur (Örn: F-16, P-72, Atmaca Füzesi):")

if st.button("Araştır ve Kart Oluştur"):
    if query:
        with st.spinner("İnternetteki teknik kaynaklar taranıyor..."):
            # 3. DuckDuckGo ile Ücretsiz İnternet Araması
            # 'savunma sanayii' ve 'özellikleri' kelimelerini ekleyerek sonuçları daraltıyoruz
            search_query = f"{query} savunma sanayii teknik özellikleri"
            results = DDGS().text(search_query, max_results=5)
            
            # Bulunan metinleri birleştir
            context = "\n\n".join([f"Kaynak: {r['href']}\nİçerik: {r['body']}" for r in results])
            
        with st.spinner("Yapay Zeka verileri analiz edip kartı hazırlıyor..."):
            # 4. Yapay Zekaya Görev Verme (Prompt)
            prompt = f"""
            Sen bir savunma sanayii ve askeri havacılık uzmanısın. Aşağıdaki internet arama sonuçlarını kullanarak bana '{query}' hakkında bir bilgi kartı oluştur. 
            Eğer verilen metinlerde teknik bilgi yoksa uydurma. Çıktıyı Markdown formatında, net ve profesyonel bir kart gibi hazırla.

            Format tam olarak şöyle olmalı:
            ### 🚀 [Unsur Adı]
            * **Kategori:** (Örn: Deniz Karakol Uçağı, Yakın Hava Savunma, AESA Radar)
            * **Üretici / Ülke:** 
            * **Temel Özellikler:** (Menzil, hız, mühimmat kapasitesi, sensörler vb. - Madde madde)
            * **Kısa Özet:** (Ne işe yaradığına dair 2-3 cümlelik teknik bir özet)

            Arama Sonuçları:
            {context}
            """
            
            # Gemini'den yanıtı al
            response = model.generate_content(prompt)
            
            # 5. Sonucu Ekrana Yazdır
            st.success("Araştırma Tamamlandı!")
            st.markdown(response.text)
            
            # Kaynak Linklerini Ekrana Bas
            st.divider()
            st.subheader("🔗 Okunan Kaynaklar")
            for r in results:
                st.markdown(f"- [{r['title']}]({r['href']})")
    else:
        st.warning("Lütfen aramak için bir unsur adı yazın.")