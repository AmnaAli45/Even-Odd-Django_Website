from django.shortcuts import render
def home(request):
    data = {}
    if request.method == "POST":
        
        
        try:
            num1 = int(request.POST.get("num1"))
            if num1%2 == 0:
                res = "Even"
            elif num1%2 !=0:
                res = "Odd"
            data ={
                "num1":num1,
                "res":res
            }
        except Exception as e:
            print(e)
    return render(request,"home.html",data)