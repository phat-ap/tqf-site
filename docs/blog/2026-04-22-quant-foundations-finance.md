# Quant Foundational Knowledge ตอน การเงิน

*22 เมษายน 2026 · ภัทร อภิวัฒนกุล*

![Quant Foundational Knowledge ตอน การเงิน](images/2026-04-22-quant-foundations-finance.jpg)

เราเคยคุยกันเรื่อง Programming และคณิตศาสตร์ไปแล้ว วันนี้พูดถึงรากฐานที่สาม ซึ่งหลายคนมองข้าม นั่นคือ Finance ครับ

## ทำไม Finance ถึงสำคัญสำหรับ Quant?

คนสาย Quant มักต้องเขียนโค้ดเก่ง สถิติแน่น แต่พอถามถึงพลวัตรต่าง ๆ ในโลกการเงิน อาจโนไอเดียเลย ซึ่งถามว่าต้องรู้แค่ไหน ผมไม่ได้คิดว่าต้องไปจบโทการเงินหรือสอบ CFA ขนาดนั้น แต่อย่างน้อยควรพอรู้ที่จะตั้งคำถามกับสิ่งที่เราทำอยู่ครับ

อย่างเช่นถามผมทำงานเกี่ยวกับตราสารหนี้ ผมอาจจะเอาข้อมูลในอดีตมีวิเคราะห์ต่าง ๆ นานา แต่คุณเข้าใจ Conventions ต่าง ๆ และผลกระทบของมันแค่ไหน คุณเข้าใจการตีความ Term Structure โดยคนอื่น ๆ ในตลาดมากน้อยแค่ไหน

อะไรที่กำลังแยกเราจากคนที่ทำงานด้าน Data analytics หรือ Infrastructure? หลายคน Dev ตาม Requirement คนอื่น และหลายคน Dev โดยไม่มี Requirement อะไรเลย

แต่ความเข้าใจด้าน Finance ไม่ได้มีไว้แค่ให้ผ่านสัมภาษณ์ มันคือ context ที่ทำให้โมเดลของเราสมเหตุสมผล ถ้าไม่รู้ว่าหลักทรัพย์ที่กำลังจำลองอยู่มันทำงานอย่างไรในโลกจริง ผลลัพธ์ที่ได้ก็แค่ตัวเลขที่ไม่มีความหมาย

## หัวข้อหลักที่ควรรู้

### 1. Corporate Finance และ Valuation

พื้นฐานที่สุดคือการเข้าใจว่ามูลค่าของสินทรัพย์มาจากไหน ตั้งแต่ Time Value of Money, Discounted Cash Flow (DCF) ไปจนถึงแนวคิดเรื่อง cost of capital และ capital structure ถ้าเคยผ่าน CFA Level 1 มาก็ถือว่าครอบคลุมส่วนนี้ได้ดีมาก

### 2. Fixed Income

สายนี้ค่อนข้าง underrated ในสายตาคนที่อยากเป็น Quant แต่ตลาดตราสารหนี้ใหญ่กว่าตลาดหุ้นมาก และ concepts หลายตัวอย่าง duration, convexity, yield curve, และ credit spread เป็น building blocks ของ Quant Finance ในหลายสาขา ตั้งแต่ risk management ไปจนถึง derivatives pricing

### 3. Derivatives และ Options

ผมมองว่านี่คือ "หัวใจ" ของ Quant Finance เพราะ derivatives คือจุดที่การเงินและคณิตศาสตร์มาบรรจบกันอย่างชัดเจนที่สุด ต้องรู้ว่า Forward, Futures, Swaps, Options แต่ละตัวทำงานอย่างไร payoff เป็นแบบไหน และทำไมเราถึง price มันด้วยวิธีที่ใช้กันอยู่ ก่อนที่จะไปเรียน Black-Scholes หรือ Greeks

### 4. Portfolio Theory และ Risk

ตั้งแต่ Mean-Variance Optimization ของ Markowitz ไปจนถึง CAPM, Factor Models, และ risk measures อย่าง VaR หรือ Expected Shortfall ส่วนนี้เป็น bridge ที่เชื่อมทฤษฎีเข้ากับการบริหารพอร์ตจริง

## มีข้อสังเกตอยู่อย่างหนึ่ง

Finance ไม่เหมือน Math ตรงที่มันมี conventions และ market practices ที่ไม่ได้ derive จากหลักการล้วนๆ เสมอไป

บางอย่างมันเป็นแบบนั้นเพราะตลาดมันเป็นแบบนั้น

ดังนั้นการเรียนรู้จากคนที่ทำงานจริงในวงการ หรืออย่างน้อยจาก textbook ที่อยู่กับ practice อาจให้ "ประโยชน์" มากกว่าการอ่านแต่ Academic papers เพื่อหาสัญญานถัดไป (ระวังหา Returns แต่ไม่รู้จัก Slippage ระวังการมีโมเดลมา Demo แต่ตอบคำถามไม่ได้ครับ)

ความรู้ด้าน Finance ที่แน่นไม่ได้ทำให้คุณเป็น Quant แต่การขาดมันจะทำให้งานของคุณอาจมีช่องโหว่

---

[ดูโพสต์นี้บน Facebook](https://www.facebook.com/photo/?fbid=122159565590959637&set=pb.61578789130423.-2207520000)
