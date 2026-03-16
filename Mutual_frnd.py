def show_friends(user, friends):
    print("\nFriends of", user, ":")
    for i in friends:
        print(i)
def mutual_friends(friends1, friends2):
    mutual=friends1 & friends2
    if mutual:
        print("\nMutual Friends:")
        for friend in mutual:
            print(friend)
    else:
        print("\nNo mutual friends.")
def main():
    user1=input()
    user2=input()
    frnd_user1=set(input().split())
    frnd_user2=set(input().split())
    show_friends(user1, frnd_user1)
    show_friends(user2, frnd_user2)
    mutual_friends(frnd_user1, frnd_user2)
main()