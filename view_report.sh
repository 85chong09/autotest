#!/bin/bash
#当前目录
filepath=$(pwd)
resultspath="$filepath/reports/allure-results"
reportpath="$filepath/reports/allure-html"
allurepath="$filepath/allure/bin"
#进入目录并执行allure命令
cd "$allurepath"
#生成报告
./allure generate "$resultspath" -o "$reportpath" --clean
#打开报告
./allure open "$reportpath"