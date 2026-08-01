#Operators and precendence
#RULES OF OPERATOR PRECEDENCE
#1. Parenthesis(Highest precedence) - () 
#2. Exponentiation{**} NOTE- Right to left associativity
#3. Addition and subtraction (+x;-x){uniary operators}
#4. Multiplication and division (*;/, //,%)
#  +,-
#  <<;>>
#  ~
#  ^
#  |
#  is,isnot,in,notin
#  <,<=,>,>=,==,!=
#  NOT
#  And
#   OR
#  If-else
#  Lambda
#  =,+=,-=,*=,/=,//=,%=,**={Lowest precedence} NOTE- Right to left associativity

#NOTE-REST ALL LEFT TO RIGHT ASSOCIATIVITY 

#EXAMPLE = 10 + 5*6 -1
# SO ACC. TO PRECEDENCE RULES
# 1. 5*6 = 30
# 2. 10 + 30 = 40 {HERE WE HAVE TO STOP BECAUSE OF LEFT TO RIGHT ASSOCIATIVITY}
# 3. 40 - 1 = 39
#DONE

#if(5>2):
    #print("the number is greater than 2")4

#if else statement
#WAP to check whether a number is positive or not

n = int(input("enter a number: "))
if (n>0):
    print("the number is positive")
else:
    print("the number is not positive")

    
