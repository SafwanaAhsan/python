name= input("Enter your real name, Agent :")
gadget=input("Enter your favorite gadget:")
agent_number= 7
speed_rating=9.5
is_active=True
print("Name:", name,"->type:",type(name))
print("Gadget:",gadget,"->type:",type(gadget))
print("Agent Number:",agent_number,"->type:",type(agent_number))
print("Speed Rating:",speed_rating,"->type:",type(speed_rating))
print("Is Active:",is_active,"->type:",type(is_active))
agent_number_text= str(agent_number)
speed_rating_text=str(speed_rating)
print("Agent Numer as text:",agent_number_text,"-> type:",type(agent_number_text))
print(name[0:3])
print(name[-1:])
print(name[::-1])