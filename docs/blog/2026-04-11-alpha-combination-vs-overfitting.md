# 📊 Alpha Combination vs Overfitting เมื่อ Sharpe สูงกว่าไม่ได้แปลว่าดีกว่า

*11 เมษายน 2026 · ภัทร อภิวัฒนกุล*

![Alpha Combination vs Overfitting](images/2026-04-11-alpha-combination-vs-overfitting.jpg)

มีคนถามเมื่อวานว่า ถ้าเราเอา alpha หลาย ๆ ตัวมา combine กันก่อน submit เข้า WorldQuant Brain มันต่างจากการ overfit เข้า noise ยังไง?

คำถามนี้ดีมาก และมันทำให้ผมนึกถึง analogy จาก portfolio optimization ขึ้นมาทันที

📐 ใครเคยทำ Mean-variance optimization น่าจะรู้จักปัญหาคลาสสิกข้อนึง แม้พอร์ตจะ "Optimal" ในทางคณิตศาสตร์ แต่มันอาจไม่ Stable เลย เลื่อน Assumption นิดนึง เปลี่ยน Risk หรือ Return requirement เล็กน้อย Composition ของพอร์ตอาจเปลี่ยนหน้ามือเป็นหลังมือ

ถ้า Composition เปลี่ยนง่ายขนาดนั้น แปลว่าเราไม่ได้จับ signal ที่แข็งแรง เราแค่ fit กับ noise ในข้อมูล

💡 สิ่งที่ทำได้คือ แทนที่จะไล่หา portfolio ที่ "Optimal ที่สุด" แต่หาตัวที่ Stable กว่า (ใส่เข้า Objective function ได้นะ)

อยู่ใกล้ efficient frontier แต่ถ้าปรับ input ไปนิดนึง composition ไม่หนีไปไหน
ตรรกะเดียวกันนี้ apply กับการ combine alpha ครับ

ถ้าคุณมี combined alpha ที่ Sharpe ดูสวย แต่พอลองเปลี่ยน weight ระหว่าง alpha เพียงเล็กน้อย แล้ว risk/return profile เปลี่ยนแบบฮวบ นั่นไม่ใช่สัญญาณที่ดี โดยเฉพาะในโลกจริงที่มี transaction cost, turnover requirement, และ rebalancing constraint อยู่

📊 ในรูปที่แนบมา จะเห็นว่า row บนกับ row ล่างมี Sharpe ต่างกัน แต่ row ล่างมีความ stable กว่าชัดเจน ค่าต่าง ๆ กระจายสม่ำเสมอกว่า ไม่ได้โดดขึ้นมาแบบ outlier ที่ช่อง 2.5
Sharpe ที่สูงกว่าไม่ได้การันตีว่า alpha นั้นดีกว่าเสมอไป บางทีมันแค่บอกว่าคุณ fit noise ได้แม่นกว่า

ผมคิดว่าการ combine alpha ที่ดีนั้น ไม่ต่างจากการสร้างพอร์ตที่ดี เป้าหมายไม่ใช่ optimization แต่เป็น robustness ครับ

---

[ดูโพสต์นี้บน Facebook](https://www.facebook.com/photo/?fbid=122158037996959637&set=pb.61578789130423.-2207520000)
