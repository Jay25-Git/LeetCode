class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        list_a=[]
        for i in range(1,n+1):
            if i%3==0 and i%5==0:
                list_a+=["FizzBuzz"]
            elif i%3==0:
                list_a+=["Fizz"]
            elif i%5==0:
                list_a+=["Buzz"]
            else:
                list_a+=[str(i)]
        return list_a
        