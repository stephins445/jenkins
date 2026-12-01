# Student Project: Two-Agent Jenkins CI Pipeline

## Goal

Build a Jenkins pipeline that checks the same small application on **two separate Jenkins agents at the same time**. The pipeline should report success only when both agent runs pass.

**Suggested time:** 60–90 minutes  
**Level:** Beginner to intermediate  
**Team size:** Individual or pairs

## What students will build

A declarative Jenkins pipeline that:

1. Checks out the project once.
2. Runs validation on two agents in parallel (for example, `linux-agent` and `linux-agent-2`, or agents labelled `agent-a` and `agent-b`).
3. Runs the app's tests on each agent.
4. Archives the test results and a small build artifact.
5. Fails clearly if either agent's checks fail.

The two agents must be distinct Jenkins nodes. Two executors on one node do not meet the requirement.

## Scenario

A team wants every code change checked on two independent build machines before it can be merged. Create a Jenkins job for this repository and make the two checks run concurrently to reduce waiting time.

## Starter files

- `Jenkinsfile` — pipeline skeleton with TODOs.
- `app/greeting.py` — tiny application to validate.
- `tests/test_greeting.py` — basic test cases.

## Before you start

Your instructor or lab administrator should provide a Jenkins controller with two online agents. Give each agent a label, such as `agent-a` and `agent-b`, and ensure both have Python 3 installed. Create a Pipeline job pointing to this repository. If your lab uses different labels or a different source-control setup, update the starter pipeline accordingly.

## Student tasks

1. Review the app and tests. Run the tests locally if Python is available.
2. Complete the TODOs in `Jenkinsfile`.
3. Use a parallel stage with one branch pinned to each agent label.
4. Have both branches check out the source and run the tests.
5. Add a short, unique line to `agent-report.txt` on each agent, then archive the reports and test output.
6. Trigger the job and confirm the Jenkins stage view shows both branches running in parallel on different nodes.
7. Make one test fail and confirm the overall job fails; restore it afterward.

## Completion checklist

- [ ] Both agents are online and have distinct labels.
- [ ] The pipeline actually allocates two different agents.
- [ ] The two test branches run in parallel.
- [ ] The pipeline succeeds when both test runs pass.
- [ ] The pipeline fails when either test run fails.
- [ ] Jenkins keeps the reports or artifacts from the run.
- [ ] The run log or stage view provides evidence of both node names.

## Fast path

Use the starter `Jenkinsfile`, replace the two sample labels with the labels supplied by your instructor, and run the job. If you get stuck, first check that both agents are online, that labels match exactly, and that Python is installed on each node.

## Deliverables

Submit the completed `Jenkinsfile` and a screenshot or short note showing the two parallel branches ran on two different agents. Include one sentence describing what happened when you intentionally caused a test failure.

## Assessment (10 points)

| Area | Points |
|---|---:|
| Correct use of two distinct agents | 3 |
| Parallel execution | 2 |
| Tests run and pipeline reports failures | 2 |
| Artifacts/reports are archived | 2 |
| Clear evidence and readable pipeline | 1 |

## Optional extensions

- Add a `post` section that always archives results and reports success or failure.
- Add a timeout and timestamps.
- Make the two agents use different operating systems or Python versions.
- Add a third agent and compare total runtime with sequential execution.
