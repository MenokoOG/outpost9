# Outpost 9 test plan

Goal: nobody gets hurt because of our software.

| Risk | Level | How we test it |
|---|---|---|
| Wrong oxygen warning | High | Unit tests at 15.9, 16, 18.9 and 19 |
| Airlock opens under pressure | High | Unit tests that expect AirlockError |
| Bad sensor data crashes the station | Medium | Integration test with a broken CSV |
| Report looks untidy | Low | A quick look by hand |

Start when: the program runs and sample data exists.
Stop when: all high-risk tests pass and branch coverage is 85% or more.