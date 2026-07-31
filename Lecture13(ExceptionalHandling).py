#Example 1
# try:
#     far = float(input("Enter Fahrenheit Temperature :"))
#     cel = (far - 32.0)*5.0/9.0
#     print(cel)
# except:
#     print("An error occured")
# print("Gr8 going")

#Example 2
#Example 2: Three errors are there in the try block: ZeroDivisionError, NameError, and TypeError
# A try clause is executed up until the point, where the first exception is encountered
# try:
#     #z = 45 / 0
#     #print(z)
#     a = 34 + 'hello'
    
# # This block will exectue the program without any crash
# except Exception as e:
#     print("An error occurred")


#Example 3
# try:
#     a = z
#    #z = 45 / 0
#   #print(z)
#    #a = 34 + 'hello'
    

# except Exception as e:
#     print("Exception occured: ", e)
#Using Finally keyword in Exceptional Handling
try:
    #z = 45 / 0
    #print(z)
    #a = 34 + 'hello'
    #list1 = [1, 5, 9]
    #print(list1[3])
    a = 10
    print(a)
    #import kakamanna             #ModuleNotFounderror
except ZeroDivisionError:
    print("ZeroDivisionError Occurred and Handled")
except NameError:
    print("NameError Occurred and Handled")
except TypeError:
    print("TypeError Occurred and Handled")
except IndexError:
    print("IndexError Occurred and Handled")
except ModuleNotFoundError:
    print("ModuleNotFoundError Occurred and Handled")
else:
    print("All ok")
finally:
    print("Finally")