# try:
#     z="x"+ 1
# except TypeError:
#     print("TypeError: You cannot concatenate a string and an integer.")
# else:
#     print("No error occurred.")
# finally:
#     print("Execution completed.")

# try:
#     z="x","x"
# except TypeError:
#     print("TypeError: You cannot concatenate a string and an integer.")
# else:
#     print("No error occurred.")
# finally:
#     print("Execution completed.")

# try:
#     a=a+10
#     l=[1,2,3]
#     print(l[5])
#     a=10/0
#     k={1:1,2:2,3:3}
#     print(k[5])
#     c=int(input("Enter a number: "))
#     z="x"+1
# except TypeError:
#     print("we cant add different data types.")
# except IndexError:
#     print("IndexError: List index is out of range.")
# except ZeroDivisionError:
#     print("ZeroDivisionError: You cannot divide by zero.")
# except ValueError:
#     print("ValueError: Invalid value entered.")
# except KeyError:
#     print("KeyError: Key not found in the dictionary.")
# except NameError:
#     print("NameError: Variable 'a' is not defined.")
# else:
#     print("No error occurred.")
# finally:
#     print("Execution completed.")

# try:
#     a=a+10
#     l=[1,2,3]
#     print(l[5])
#     a=10/0
#     k={1:1,2:2,3:3}
#     print(k[5])
#     c=int(input("Enter a number: "))
#     z="x"+1
# except (TypeError, IndexError, ZeroDivisionError, ValueError, KeyError, NameError) as e:
#     print(f"Error occurred: {e}")

# else:
#     print("No error occurred.")
# finally:
#     print("Execution completed.")

# try:
#     #a=a+10
#     l=[1,2,3]
#     print(l[5])
#     a=10/0
#     k={1:1,2:2,3:3}
#     print(k[5])
#     c=int(input("Enter a number: "))
#     z="x"+1
# except Exception as e:
#     print(f"Error occurred: {e}")
# else:
#     print("No error occurred.")
# finally:
#     print("Execution completed.")

# try:
#     a=int(input("Enter a number: "))
#     if a<0:
#         raise Exception("Negative number entered.")
# except Exception as e:
#     print(f"Error occurred: {e}")
# else:
#     print("No error occurred.")
# finally:
#     print("Execution completed.")



