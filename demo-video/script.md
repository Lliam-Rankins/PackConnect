# PackConnect Project 3 feature walk-through: script

Length 3:50. Voice: Kokoro af_heart (synthetic). Captions: walkthrough.srt (also burned into walkthrough.mp4).

## 0:00 Title
- 0:00.5 PackConnect helps NC State students find a peer who has already taken their course.
- 0:05.7 We took over another team's project at the fork point, commit 0728c35, and extended it without rewriting it.

## 0:12 What we inherited (0728c35)
- 0:12.8 Here is what we inherited. It all still works.
- 0:15.7 Blocking and reporting, meeting proposals, and password recovery came with it too.

## 0:22 Inherited flows in the app
- 0:22.6 Students sign in, search by course code, and open a peer's profile, which shows their availability limits.
- 0:29.4 They send advice requests, chat privately once a request is accepted, and get in-app notifications.

## 0:42 What we added
- 0:43.4 Since the fork, we added four features.

## 0:47 Search by course title
- 0:47.6 First, finding an advisor. Search now takes a course title as well as a code: "software engineering" suggests CSC 510.

## 0:59 Original course-only search
- 0:59.4 The original search lists everyone who took the course in alphabetical order, so the best person for your problem can be buried.

## 1:07 Ranked advisor matching
- 1:07.6 Now you also say what you need help with. Casey types "slow database queries".
- 1:12.9 Advisors are ranked by keywords and meaning, then adjusted for ratings, helpful answers, and free slots.
- 1:19.6 Marcus, who lists slow queries and indexing, comes first, with a Best match badge and chips that say why.

## 1:26 M0 evaluation
- 1:27.1 We measured this on synthetic data: 120 requests and 180 advisors.
- 1:33.6 A suitable advisor is in the top three for 68.3% of requests with ranked matching, against 21.7% for the original course search.

## 1:44 Course Q&A: Casey asks
- 1:44.4 Second, a course question board, so advice no longer stays inside private chats.
- 1:49.9 Casey asks how to find out why a query is slow in a CSC 540 project.

## 1:56 Course Q&A: Marcus answers
- 1:57.3 Marcus, who has taken that course, answers.

## 2:04 Course Q&A: helpful + search
- 2:04.7 Casey marks the answer as helpful. Anyone signed in can search the board and find it later.

## 2:14 Request, accept, live chat (side by side)
- 2:14.7 Third, live messaging. Casey, on the left, sends Marcus an advice request.
- 2:24.6 Marcus's bell lights up in under a second. He opens it and accepts.
- 2:38.5 The original app reloaded open chats every three seconds. Now each message shows up on the other screen in under a second.
- 2:46.5 The server sends a Supabase signal with no message content; the browser then fetches the update through our own Flask API.

## 2:54 Course feedback
- 2:55.1 Fourth, course feedback. When the advice is done, Casey completes the request, then rates it and leaves a comment.
- 3:07.8 The review appears on Marcus's profile, tied to the course.

## 3:12 Tests
- 3:13.3 How do we know the old parts still work? On the combined build, all 103 frontend tests pass, and lint and the production build are clean.
- 3:22.4 The 45 backend tests that need no database run with no failures, and the 16 evaluation tests pass.
- 3:30.0 Continuous integration passed on our branches.
- 3:33.1 Since the fork, we added 195 tests: 51 frontend, 128 backend, and 16 for the evaluation.

## 3:44 End
- 3:44.6 PackConnect: find the right peer, learn from their answers, and rate the advice.
