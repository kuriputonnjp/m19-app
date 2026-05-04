import streamlit as st
import random
import time

# ページの設定
st.set_page_config(page_title="S&W M19 Russian Roulette", page_icon="🔫")

st.title("🔫 S&W M19 Russian Roulette")
st.write("Smith & Wesson M19 モデルへようこそ。運命を選んでください。")

# サイドバーまたはメイン画面で弾数を設定
bullet_count = st.number_input("込める弾の数 (1-6)", min_value=1, max_value=6, value=1)

if st.button("弾を込めてシリンダーを回す"):
    # 確率の計算
    chamber = [1] * bullet_count + [0] * (6 - bullet_count)
    random.shuffle(chamber)
    
    # 演出：プログレスバーとスピン
    with st.spinner('シリンダーが激しく回転中...'):
        time.sleep(1.5) # 溜めの時間
    
    # 結果判定
    result = chamber[0]
    
    if result == 1:
        st.error("💥 YOU ARE DEAD")
        st.subheader("ドォォォォン！！ (S&W M19より発射)")
        st.snow() # 画面にエフェクト
    else:
        st.success("🍀 SAFE")
        st.subheader("カチッ...（空砲でした）")
        st.balloons() # お祝いエフェクト

st.info("※このアプリはジョークアプリです。")