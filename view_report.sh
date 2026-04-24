#!/bin/bash
#当前目录
filepath=$(pwd)
reportpath="$filepath/reports/allure-html"
allurepath="$filepath/allure/bin"
#进入目录并执行allure命令
cd "$allurepath"
./allure open "$reportpath"