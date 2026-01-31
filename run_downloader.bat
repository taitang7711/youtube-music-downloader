@echo off
title Tool Tai Nhac Tu Dong
echo Dang kiem tra va cai dat thu vien can thiet...
pip install --upgrade -r requirements.txt

cls
echo ========================================================
echo               TOOL TAI NHAC TU DONG
echo ========================================================
echo.
echo Luu y: De chuyen doi sang MP3, ban can cai dat FFmpeg.
echo Neu chua co, ban co the tai tai: https://ffmpeg.org/download.html
echo.
echo Dang bat dau tai khoang 1000 bai hat...
echo Qua trinh nay co the mat nhieu thoi gian, vui long doi.
echo.

python download_music.py

echo.
echo Da hoan thanh tat ca!
pause
