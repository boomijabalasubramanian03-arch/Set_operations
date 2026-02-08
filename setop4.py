req = []
n1 = int(input("ENTER NO OF SKILLS REQUIRED:"))
for i in range(0,n1):
    sr = input("ENTER THE SKILLS REQUIRED : ")
    req.append(sr)
app = []
n2 = int(input("ENTER NO OF SKILLS APPLICANT:"))
for i in range(0,n2):
    sa = input("ENTER THE SKILLS OF APPLICANT : ")
    app.append(sa)
out = []
n3 = int(input("ENTER THE NO OF OUTDATED SKILLS:"))
for i in range(0,n3):
    so = input("ENTER THE SKILLS THAT ARE OUTDATED : ")
    out.append(so)
set1 = set(req);set2 = set(app);set3 = set(out)
print("THE SKILLS REQUIRED BUT NOT WITH APPLICANT ARE :",(set1-set2)-set3)
