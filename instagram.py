class Profile:
    def __init__(self,username,password,bio):
        self.username=username
        self.password=password
        self.bio=bio
        self.followers=0
        self.following=0
        self.posts=[]
        self.inbox=[]
        self.story=[]

    def createpost(self,caption):
        self.posts.append(caption)
        print(f"Post added {caption}")  

    def follower(self,user):
        if user==self:
             print("you cannot follow yourself ")

        else:
            self.following+=1
            user.followers+=1

    def unfollow(self,user):
        if user==self:
            print("you cannot unfollow yourself")

        else:
            self.following-=1
            user.followers-=1

    def sendmessage(self,dm,user):
        user.inbox.append((self.username, dm))
        print(f"✉️ {self.username} sent a message to {user.username}: {dm}")

    def showprofile(self):
        print(f"Profile:{self.username ,self.bio}")
        print(f"Followers:{self.followers}")
        print(f"Following:{self.following}")
        print(f"Posts:{self.posts}")
        print(f"Inbox:{self.inbox}")



user1=Profile("Megan","meg123","faith")
user2=Profile("Ace","ace123","star")

user1.createpost("Sunsets and Smiles")
user2.follower(user1)
user1.follower(user2)
user2.sendmessage("hi megan",user1)


user1.showprofile()
user2.showprofile()


print("hello")
print("worklflow ")