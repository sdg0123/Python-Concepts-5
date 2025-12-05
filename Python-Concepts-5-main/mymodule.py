def greeting(name,age,country):
    return f"Hello, {name},i am {age},I am from {country}!"

def math_operation(b, a, operator): 
    if operator=='+':
     print("Addition =",float(a)+float(b))
    elif operator=='-':
     print("Subtraction =",float(a)-float(b))
    elif operator=='*':
     print("Multiplication =",float(a)*float(b))
    elif operator=='/':
     print("Division =",float(a)/float(b))
    elif operator=='%':
     print("Modulus =",float(a)%float(b))
    elif operator=='**':
     print("Exponentiation =",float(a)**float(b))
    elif operator=='//':
     print("Floor Division =",float(a)//float(b))
    elif operator=='check':
        if float(a)%2==0 :
             print(f"{a} is even") 
        if float(b)%2==0:
                return f"{b} is even" 
        if float(a)%2!=0:
                return f"{b} is odd"  
        if float(b)%2!=0:
             return f"{b} is odd"
    elif operator=='square':
     print("square =",float(b)**2)
     print("square =",float(a)**2)
    else:
     return "Invalid operator"
    
    
        