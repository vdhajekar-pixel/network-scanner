import ipaddress


def validate_ip(text:str):
    """Return the normalized IPv4 Address string

    Leading and trailing whitespaces is removed before validation.
    Return ValueError if the text is not a valid IP Address
    """
    cleaned = text.strip()
    try:
        address = ipaddress.IPv4Address(cleaned)
    except ValueError:
        raise ValueError(f"Invalid IPv4 Address {text!r}") from None
    return str(address)

#tast cases
#print(validate_ip(" 127.0.0.1 "))
#print(validate_ip("192.168.1.10"))
#validate_ip("999.1.1.1")
#validate_ip("")

#for test in ["","999.1.1.1"]:
#    try:
#        validate_ip(test)
#    except ValueError as e:
#        print("Caught",e)


#new function

def validate_port_range(start:int,end:int) -> None:
    """Raise an error if the port range is invalid. Return None on Success
    
    Raises:
          TypeError:  if start or end is not an int
          ValueError: if a port is outside 1-65535 or start>end
    """
    if type(start) is not int:
        raise TypeError(f"start must be an int, got {type(start).__name__}")
    if type(end) is not int:
        raise TypeError(f"end must be an int, got {type(start).__name__}")
    if start < 1:
        raise ValueError(f"start must be at least 1, got {start}") from None
    if start > 65535:
        raise ValueError(f"start must be at most 65535, got {start}")
    if end < 1:
        raise ValueError(f"end must be atleast 1, got {end} ")
    if end > 65535:
        raise ValueError(f"end must be atmost 65535, got {end}")
    if start > end:
        raise ValueError(f"start ({start}) must be <= end ({end})")
        
#try:
#    validate_port_range(100,50)
#except ValueError as e:
#    print("Caught",e)   

#try:
#    validate_port_range(65536,65535)
#except ValueError as e:
#    print("Caught",e)     
    
#try:
#    validate_port_range(80,0)
#except ValueError as e:
#    print("Caught",e)   

#try:
#    validate_port_range(80,80)
#except ValueError as e:
#    print("Caught",e)   

#for args in [(80,80),(1,65535),(0,80),(80,65536),(100,50),(80,"90")]:
#    try:
#        validate_port_range(*args)
#        print("OK",args)
#    except (TypeError,ValueError) as e:
#        print("Caught",e)