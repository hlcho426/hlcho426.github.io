---
title: "블로그 마스코트 잉잉 - AI로 3D 모델 만들어보기 1탄"
date: 2026-10-14 08:40:00 +0900
description: "AI로 블로그 마스코트 잉잉 3D 모델을 세 차례 만들어 본 기록."
series: 잉잉이 AI 3D 모델링
series_title: "1탄. GPT Sol과 Astra로 모델링하기"
categories: [게임 제작 공부, 3D 모델링]
tags: [유니티, 3D 모델링, 블렌더, Astra, GPT]
---

{% include series.html %}

## 첫 번째 모델링 with Sol
{:.briefing-heading}

아무 생각없이 GPT Sol에게 잉잉이의 모델링을 맡겼다.<br>
괴물이 나왔다... <br>
![v1정면](/assets/img/3dmodel/inging-v1-front.png){: width="700" height="700"}
![v1측면](/assets/img/3dmodel/inging-v1-side.png){: width="700" height="700"}
![v1후면](/assets/img/3dmodel/inging-v1-back.png){: width="700" height="700"}

## 두 번째 모델링 with Sol
{:.briefing-heading}

이게 다 삼면도가 없어서 그런가? 하는 생각이 들었다.<br>
그래서 Sol에게 삼면도를 그리라고 했다.<br><br>
삼면도도 3번을 수정했다.<br>
삼면도 버전 1은 너무 불룩했다. 지금 보니까 괜찮긴 함...<br>
![v1삼면도](/assets/img/3dmodel/inging-v2-approved-turnaround-001.png){: width="1983" height="793"}
하여간 그래서 삼면도 v2를 만들었다. 그런데 측면이 너무 납작했음.<br> 
![v2삼면도](/assets/img/3dmodel/inging-v2-approved-turnaround-002.png){: width="1983" height="793"}
결국 삼면도 v3에서 멈췄다. 이 정도면 괜찮겠지 싶었음.<br>
![v3삼면도](/assets/img/3dmodel/inging-v2-approved-turnaround-003.png){: width="1983" height="793"}

그리고 모델링을 맡겼다.<br>
잘 나올 줄 알았지... <br>
![v2정면](/assets/img/3dmodel/inging-v2-front.png){: width="700" height="700"}
![v2측면](/assets/img/3dmodel/inging-v2-side.png){: width="700" height="700"}
![v2후면](/assets/img/3dmodel/inging-v2-back.png){: width="700" height="700"}

몸통이 줄줄 흘러내렸다.<br>
약간 현타가 왔다. 아스트라여야 하나?<br>
AI가 결과물이 안 나오면 쓰는 사람이 잘못이라고 누가 그랬는데...<br> 
Sol에게 3번째 수정 요청을 하면서 이번에도 못하면 Astra에게 가겠다고 협박했다. <br>

## 세 번째 모델링 with Sol
{:.briefing-heading}

협박이 통했다. 세 번쨰 모델링은 생각보다 잘 나왔다.<br>
그런데 여기저기 셀룰라이트가 보였다.<br> 
너무 울룩불룩한데, 저걸 매끄럽게 만들어달라고 하는게 맞는지 고민하다가 Astra에게 넘겼다.<br>
![v3정면](/assets/img/3dmodel/inging-v3-front.png){: width="900" height="900"}
![v3측면](/assets/img/3dmodel/inging-v3-side.png){: width="900" height="900"}
![v3후면](/assets/img/3dmodel/inging-v3-back.png){: width="900" height="900"}

## 네 번째 모델링 with Astra
{:.briefing-heading}

아스트라에게 분명히 삼면도를 줬는데...<br>
왜 이렇게 다른 결과가 나왔는지 이해를 할 수 없었다.<br>
하지만 렌더샷 찍을 때 라이트가 예뻐서 별로 화가 나지는 않았다.<br>
![v4정면](/assets/img/3dmodel/inging-v4-front.png){: width="1200" height="1200"}
![v4측면](/assets/img/3dmodel/inging-v4-side.png){: width="1200" height="1200"}
![v4후면](/assets/img/3dmodel/inging-v4-back.png){: width="1200" height="1200"}

그래서 뱃살을 살려달라고 요청했다.<br>


## 다섯 번째 모델링 with Astra
{:.briefing-heading}

Astra는 잉잉이의 뱃살을 살리기 위해 17분이나 작업했다.<br>
결과에서 뱃살이 잘 살았다.<br>
하지만 뱃살 부분을 블렌더를 열어서 보니 혹이 보였다... 

![v5정면](/assets/img/3dmodel/inging-v5-front.png){: width="1200" height="1200"}
![v5측면](/assets/img/3dmodel/inging-v5-side.png){: width="1200" height="1200"}
![v5후면](/assets/img/3dmodel/inging-v5-back.png){: width="1200" height="1200"}

그래서 일단 멈췄다. 나중에 meshAI를 써서 만들어보고 아래 결과를 적어두겠다.
