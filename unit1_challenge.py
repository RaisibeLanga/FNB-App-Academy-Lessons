print('---WELCOME TO: "The Concert Ticket booker Platform"---')
name=input("Please Enter your full names: ")
band_artist=input("Please provide the name of the band/artist you would like to see: ").lower()

artist1=['Jay z', 'Eminen', 'Beyonce']



if band_artist == artist1[0].lower():
    print(f"Hey {name}! Your tickets to see {artist1[0]} are booked successfully! ")

elif band_artist == artist1 [1].lower():
    print(f"Hey {name}! Your tickets to see {artist1[1]} are booked successfully! ")

elif band_artist == artist1 [2].lower():
    print(f"Hey {name}! Your tickets to see {artist1[2]} are booked successfully! ")

else :
    print("You have provided invalid artist/band name!!")
    