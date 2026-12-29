import sys, urllib.request, json, urllib.error
if len(sys.argv)==1:
   print("ERROR, no username given")
   quit()
name = sys.argv[1]
#name = "torvalds"
url = 'https://api.github.com/users/{}/events'.format(name)
my_req = urllib.request.Request(url)
my_req.add_header('accept', 'application/vnd.github+json')
try:
   with urllib.request.urlopen(my_req) as e:
      print("Output - ")
      deserialised_version = json.load(e)
      jsonVersion= json.dumps(deserialised_version, indent=3)
      if deserialised_version==[]:
         quit()
      xy ={
         "CommitCommentEvent": "Created a commit comment for ",
         "CreateEvent": "Created a git branch/tag for ",
         "DeleteEvent": "Deleted a git branch/tag for ",
         "DiscussionEvent": "Created a discussion on ",
         "ForkEvent": "Forked a respository ",
         "GollumEvent":"Created/updated a wiki webpage of ",
         "IssueCommentEvent":"Partook in activity related to an issue or pull request comment regarding {} on ",
         "IssuesEvent":"Partook in activity related to an issue regarding {} on ",
         "MemberEvent":"Partook in activity related to a repository collaborators regarding {} on ",
         "PublicEvent":"Made the previously private repositiory public ",
         "PullRequestEvent":"Partook in activity related to a pull request regarding {} on ",
         "PullRequestReviewEvent":"Partook in activity related to a pull request review regarding {} on ",
         "PullRequestReviewCommentEvent":"Partook in activity related to a pull request review comment regarding {} on ",
         "PushEvent":"One commit was pushed onto ",
         "ReleaseEvent":"Partook in activity related to a release regarding {} on ",
         "WatchEvent":"Starred the repository "
      }
      messages={}
      for i in deserialised_version:
         msg=xy[i["type"]].format(i["payload"].get("action", "")) + i["repo"]["name"]

         if msg in messages.keys():
            messages[msg][2]+=1
         else:
            messages[msg]=[xy[i["type"]].format(i["payload"].get("action", "")), i["repo"]["name"] ,1]
      for v in messages.values():
         print(v[0]+v[1]+" x"+str(v[2]))
         

except urllib.error.HTTPError as e:
   errorCode = e.code
   if errorCode == 404:
      print("ERROR, Incorrect username")
   elif errorCode == 403:
      print("ERROR, forbidden")
   elif errorCode == 503:
      print("ERROR, server unavailable due to high work load")
   else:
      print("ERROR")
 
#print(sys.argv[1], "nice to meeet u")