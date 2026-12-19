#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 14:43:39 2026

@author: kubra
"""

import streamlit as st
import math

st.title("HESAP MAKİNESİ")

islem = st.selectbox(
    "Yapmak istediğiniz işlemi seçiniz:",
    ["Karekök", "Üs Alma", "Kare Alma", "Küp Alma",
     "Toplama", "Çıkarma", "Çarpma", "Bölme",
     "Faktöriyel", "Yüzde"]
)

if islem == "Karekök":
    sayi = st.number_input("Bir sayı giriniz:")
    if st.button("Hesapla"):
        if sayi >= 0:
            sonuc = math.sqrt(sayi)
            st.success(f"Sonuç: {sonuc}")
        else:
            st.error("Negatif sayının karekökü hesaplanamaz.")

elif islem == "Üs Alma":
    sayi = st.number_input("Taban sayısını giriniz:")
    us = st.number_input("Üs değerini giriniz:")
    if st.button("Hesapla"):
        sonuc = math.pow(sayi, us)
        st.success(f"Sonuç: {sonuc}")

elif islem == "Kare Alma":
    sayi = st.number_input("Bir sayı giriniz:")
    if st.button("Hesapla"):
        sonuc = math.pow(sayi, 2)
        st.success(f"Sonuç: {sonuc}")

elif islem == "Küp Alma":
    sayi = st.number_input("Bir sayı giriniz:")
    if st.button("Hesapla"):
        sonuc = math.pow(sayi, 3)
        st.success(f"Sonuç: {sonuc}")

elif islem == "Toplama":
    sayi1 = st.number_input("Birinci sayıyı giriniz:")
    sayi2 = st.number_input("İkinci sayıyı giriniz:")
    if st.button("Hesapla"):
        sonuc = sayi1 + sayi2
        st.success(f"Sonuç: {sonuc}")

elif islem == "Çıkarma":
    sayi1 = st.number_input("Birinci sayıyı giriniz:")
    sayi2 = st.number_input("İkinci sayıyı giriniz:")
    if st.button("Hesapla"):
        sonuc = sayi1 - sayi2
        st.success(f"Sonuç: {sonuc}")

elif islem == "Çarpma":
    sayi1 = st.number_input("Birinci sayıyı giriniz:")
    sayi2 = st.number_input("İkinci sayıyı giriniz:")
    if st.button("Hesapla"):
        sonuc = sayi1 * sayi2
        st.success(f"Sonuç: {sonuc}")

elif islem == "Bölme":
    sayi1 = st.number_input("Birinci sayıyı giriniz:")
    sayi2 = st.number_input("İkinci sayıyı giriniz:")
    if st.button("Hesapla"):
        if sayi2 != 0:
            sonuc = sayi1 / sayi2
            st.success(f"Sonuç: {sonuc}")
        else:
            st.error("Bir sayı sıfıra bölünemez.")

elif islem == "Faktöriyel":
    sayi = st.number_input("Bir tam sayı giriniz:", min_value=0, step=1)
    if st.button("Hesapla"):
        sonuc = math.factorial(int(sayi))
        st.success(f"Sonuç: {sonuc}")

elif islem == "Yüzde":
    sayi = st.number_input("Sayıyı giriniz:")
    yuzde = st.number_input("Yüzde oranını giriniz:")
    if st.button("Hesapla"):
        sonuc = sayi * yuzde / 100
        st.success(f"Sonuç: {sonuc}")