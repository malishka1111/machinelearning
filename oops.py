# class Playlist:
#   def __init__(self, name):
#     self.name = name
#     self.songs = []

#   def add_song(self, song):
#     self.songs.append(song)
#     print(f"Added: {song}")

#   def remove_song(self, song):
#     if song in self.songs:
#       self.songs.remove(song)
#       print(f"Removed: {song}")

#   def show_songs(self):
#     print(f"Playlist '{self.name}':")
#     for song in self.songs:
#       print(f"- {song}")

# my_playlist = Playlist("Favorites")
# my_playlist.add_song("Bohemian Rhapsody")
# my_playlist.add_song("Stairway to Heaven")
# my_playlist.remove_song("Bohemian Rhapsody")
# my_playlist.show_songs()


# class watchlist:
#   def __init__(self,wname):
#     self.wname=wname
#     self.movienames=[]

#   def addmovie(self,movie):
#       self.movienames.append(movie)
#       print(f"{movie} added to watchlist")

#   def removemovie(self,movie):
#       if movie in self.movienames:
#         self.movienames.remove(movie)
#         print(f"{movie} removed succesfully")

#   def markwatched(self,movie):
#       if movie in self.movienames:
#         print(f"{movie} marked as watched ")

#   def showlist(self):
#       print(f"Watchlist:'{self.wname}'")     
#       for movie in self.movienames:
#         print(f"-{movie}")


# watchlist1=watchlist("rom-com")
# watchlist1.addmovie("Notting hill")
# watchlist1.addmovie("how to lose a guy in 10 days")
# watchlist1.markwatched("how to lose a guy in 10 days")
# watchlist1.removemovie("Notting hill")
# watchlist1.showlist()


# class Profile:
#    def __init__(self,username):
#       self.username=username
#       self.followers=0
#       self.following=0
#       self.posts=[]

#    def addposts(self,captions):
#       self.posts.append(captions)
#       print(f"Post added succesfully")

#    def  follow(self,user):
#       if user==self:
#          print("you cannot follow yourself ")
#       else:
#          user.followers+=1
#          self.following+=1

#    def show_profile(self):
#       print(f"\n👤 Profile: {self.username}")
#       print(f"Followers: {self.followers}")
#       print(f"Following: {self.following}")
#       print("Posts:")
#       if not self.posts:
#          print(" - No posts yet!")
#       else:
#          for post in self.posts:
#             print(f" - {post}")  

# user1 = Profile("megan")
# user2 = Profile("ace")

# user1.addposts("Today I coded my first OOP class 🩷")
# user2.addposts("Gym + coffee = perfect morning ☕💪")

# user1.follow(user2)
# user2.follow(user1)
# user3=Profile("mike")
# user3.follow(user1)


# user1.show_profile()
# user2.show_profile()




            
      
fah=42
cel=(fah-32)/1.8
print(cel)

mass=58
height=157
bmi=mass/(height**2)
print(bmi)

sel=int(input("enter how many soles do you have left "))
pesos=int(input("enter how many pesos do you have left "))
reais=int(input("enter how many reais do you have left "))

amt1=sel*0.30
amt2=pesos*0.054
amt3=reais*0.19
total=amt1+amt2+amt3
print(total)