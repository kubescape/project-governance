# Contributing Guide

* [Contributor Guide](#contributing-guide)
   * [Ways to contribute](#ways-to-contribute)
  * [Reporting bugs](#reporting-bugs)
  * [Find an issue](#find-an-issue)
  * [Working on issues](#working-on-issues)
  * [Ask for help](#ask-for-help)
  * [CRA stewardship and security incident escalation](#cra-stewardship-and-security-incident-escalation)
  * [Build and test locally](#build-and-test-locally)
  * [Pull request process](#pull-request-process)
  * [Sign your commits](#sign-your-commits)

Welcome! It's awesome that you are considering contributing to Kubescape! Contributing is important and we welcome your efforts. 💖

As you get started, you are in the best position to give us feedback on areas of
our project that we need help with. 

If anything doesn't make sense, or doesn't work when you run it, please open a
[bug report](#reporting-bugs) and let us know!

### Code of conduct

Please follow our [code of conduct](CODE_OF_CONDUCT.md) in all of your interactions within the project.

## Ways to contribute

We welcome many different types of contributions including:

* New features
* Builds, CI/CD
* Bug fixes
* Documentation
* Issue Triage
* Answering questions on Slack/Mailing List
* Web design
* Communications / Social Media / Blog Posts
* Release management

Not everything happens through a GitHub pull request. You can find all the ways to become active in the Kubescape community [here](COMMUNITY.md)  

## Reporting bugs

Report bugs as GitHub issues in the repository of the affected component. If you are not sure which component is affected, open the issue in [kubescape/kubescape](https://github.com/kubescape/kubescape/issues).

Search the existing issues first, in case the bug has already been reported. A useful bug report includes:

* the version you are running (the output of `kubescape version`, or the Helm chart version for the in-cluster operator) and your operating system
* the command you ran, or the steps to reproduce the problem
* what you expected to happen and what happened instead, with any error output or logs

In kubescape/kubescape, the **Bug report** issue template asks for these details.

Do not report security vulnerabilities in public issues. Follow [SECURITY.md](SECURITY.md) instead.

## Find an issue

We track Kubescape issues and bugs on the [project board](https://github.com/orgs/kubescape/projects/4)

Contributors should pay attention to three types of labels:
1. [good first issue](https://github.com/orgs/kubescape/projects/4/views/3?sliceBy%5Bvalue%5D=good+first+issue) - these are issues suitable for new contributors.
2. [open for contribution](https://github.com/orgs/kubescape/projects/4/views/4?sliceBy%5Bvalue%5D=open+for+contribution) - these are issues suitable for someone who isn't a core maintainer.
3. [help wanted](https://github.com/orgs/kubescape/projects/4/views/5?sliceBy%5Bvalue%5D=help+wanted) - these are issues that require knowledge beyond core Kubescape functionality.

Once you find an issue you'd like to work on, follow the
[assignment rules](#triage-and-assignment) for that repository.

## Working on issues

The contribution policy below applies across Kubescape repositories after each
repository's maintainer-configured `CONTRIBUTION_POLICY_START` timestamp (ISO UTC).
See the [activation instructions](https://github.com/kubescape/workflows/blob/main/docs/contribution-policy.md#organization-rollout).
Existing PRs and older assignments are exempt from automatic closure and expiry. Before activation,
the existing process remains in effect: small changes may be proposed directly,
and larger changes should be discussed with maintainers first.

### Staged adoption

The [assignment pilot](https://github.com/kubescape/workflows/blob/main/docs/contribution-policy.md#assignment-pilot)
is off by default. Merging this policy leaves each repository's current rules in place.

1. After governance approval, pin the shared action in `kubescape/kubevuln`
   to a reviewed commit on the `main` branch of `kubescape/workflows`.
   Set `assignment-pilot: 'true'` and keep the existing `CONTRIBUTION_POLICY_START`.
2. Validate the pilot in kubevuln. Once maintainers accept the results,
   enable it in `kubescape/kubescape` using the same commit and a separate
   UTC value for `CONTRIBUTION_POLICY_START`.

Leave `assignment-pilot` unset in all other repositories.
Automatic reviews remain enabled as part of the normal maintainer routine.

### Triage and assignment

For automated checks, **triager** means GitHub Triage access and
**maintainer** means Write, Maintain or Admin access in that repository.
[MAINTAINERS.md](MAINTAINERS.md) lists project roles separately.

**Assignment pilot**

If `CONTRIBUTION_POLICY_START` is unset or in the future, follow the
existing process above. Once the policy is active, the default rules below
apply unless the repository has [enabled the pilot](#staged-adoption).

- Once `status: needs-triage` is removed, anyone can use `/assign-me` or
  `/assign @user` on an unassigned issue.
- While the label is present, only triagers and maintainers can assign
  themselves or someone else. A successful assignment clears the label
  unless someone has since reopened triage.
  The same rules apply to assignments made through GitHub.

The pilot sets two independent limits per contributor in each repository.

- **Five active issue assignments.** The limit of two per beginner label
  still applies. When reopening an issue would put you over either limit,
  the bot releases your assignment if it began on or after policy activation.
- **Five open PRs.** The check counts open PRs created since policy activation
  in PR number order. Drafts and PRs with failing checks count. A sixth PR
  fails the check until an earlier PR closes or merges. Exceeding the limit
  alone does not close a PR.

**Default rules without the pilot**

- Wait until a maintainer removes `status: needs-triage` before starting work.
- Ask a maintainer to assign you. **Self-assignment is not allowed**, including
  `/assign-me`, assigning yourself through GitHub, or a maintainer assigning
  themselves. Another maintainer must make the assignment. Creating the issue
  does not allow self-assignment. A maintainer can use `/assign @user` after triage.
- Each contributor may hold at most **three active issue assignments per
  repository**. This is not an organization-wide total and not an open-PR cap.

**In all repositories**

- At most two open assignments may carry each beginner label (`good first issue`
  or `good second issue`).
- Only maintainers can use `/unassign @user`. Contributors can
  release their own work with `/unassign-me`. Coordinate with existing assignees
  before taking over an issue.
- Share progress or open a linked draft PR. Inactive assignments follow the
  [inactivity timeline](#inactivity-timeline) below. A linked open PR or
  `📌 Pinned` protects the assignment; comments by the assignee restart its
  inactivity timer, while bot comments and other users' comments do not.

### Inactivity timeline

Assignments and PRs with requested changes use the same timeline:

- **Day 7 without activity:** the bot sends one reminder.
- **Day 14 without activity:** the bot takes the inactivity action: it releases
  the assignment, or closes the PR. This also requires at least **7 days** to
  have passed since GitHub recorded the reminder comment.

The three values (7, 14 and 7) are configured centrally in the shared
workflow's `config.json`. Day 14 is the earliest point, not a guaranteed time:
if the reminder is delayed, the action waits until 7 days after the reminder was
actually recorded. If the reminder cannot be sent, no action is taken. What
counts as activity differs for [assignments](#triage-and-assignment) and
[PRs](#linking-and-maintaining-a-pr).

### Linking and maintaining a PR

Link the assigned, triaged issue with `Fixes #number`, `Closes #number`,
`Resolves #number`, or `Refs #number` for partial work. Colon forms such as
`Fixes: #number` also work. The **Contribution policy**
check verifies the issue link, triage, assignment and duplicate PRs. A fixing PR
for an untriaged issue is automatically closed. PRs linked to an issue not
assigned to their author also close, including `Refs` PRs. Missing issue links
fail the check.

Only one open linked PR per issue is allowed: the earliest eligible PR from a current
assignee is kept and later ones close with a link to it. Both `Fixes` and `Refs`
count, including drafts. Earlier PRs from non-assignees do not block the assignee.
After triage and assignment, reopen the same PR if no earlier linked PR covers
the issue (see also
[reopening a PR closed for inactivity](#reopening-a-pr-closed-for-inactivity)).
Split independent work into separate issues. These checks run when GitHub
dispatches the workflow; closure is not synchronous with PR submission.

When a human maintainer requests changes, the bot tracks whose turn it is to
act, using the most recent request. Inactivity is measured from that request,
not from the PR's `updated_at` time.

- **Contributor's turn:** the response window starts at the request and follows
  the [inactivity timeline](#inactivity-timeline). At day 7 the bot sends a
  reminder and adds `status: stale`. At day 14, at least 7 days after the
  reminder, it closes the PR.
- **Maintainer's turn:** a push by the PR author, or a comment, inline reply or
  review by the author after the request, moves the PR to waiting-for-review.
  This does not claim that the findings are fixed. A PR waiting for review is
  not closed for contributor inactivity, however long the review takes. A new
  request for changes starts a fresh response window with its own reminder.

Bot comments, other users' comments, labels and other PR updates neither restart
the window nor count as a response. Approval, dismissal of the change request or
`📌 Pinned` also protects against closure. PRs waiting for their first review
are not closed. Closing an unmerged PR releases its author's linked
fixing-issue assignment unless another open linked PR still uses it or a later
reassignment has occurred.

#### Reopening a PR closed for inactivity

If the policy bot closed your PR for inactivity, you can reopen it. The bot then
tries to restore your previous issue assignment and the `📍 Assigned` label, and
a new response window starts. Restoration is conditional, not guaranteed. It
happens only if:

- the bot closed the PR for inactivity and you, the author, reopened it;
- each linked issue is still open, triaged and unassigned;
- you remain within the assignment limits;
- no other eligible PR exists for the issue; and
- the PR passes all other policy checks.

When a PR links several issues, restoration is all or nothing: if any issue
cannot be restored, none is. A closure gets one recovery attempt; reopening the
PR again later does not trigger another. If restoration is not possible, the bot
comments with the reason instead of leaving you to assume the assignment was
restored, and the PR is closed again by the normal assignment check. In that
case, get assigned before reopening again. A PR closed by a
person, or by the bot for another reason, is not eligible for recovery.

Maintainer and bot PRs are exempt from automated issue-link checks, the open
PR limit and closure. Repositories with issues disabled skip
issue-link and assignment requirements, but use the same requested-changes
inactivity process. Archived repositories are not modified by rollout.

The shared implementation and activation steps live in
[kubescape/workflows](https://github.com/kubescape/workflows/blob/main/docs/contribution-policy.md).
Installing a shared action does not automatically install its caller in every
repository: maintainers roll it out and configure the required status explicitly.

### Check results and recovery

The automation updates the **Contribution policy** check on the PR's head commit.
All open PRs sharing that commit must pass; an exempt or valid sibling cannot
replace another PR's failure. A sibling may remain blocked until the failing PR
is fixed or closed and the check runs again. Validate this with fork PRs during
the Kubevuln pilot before enabling the required check.

Pre-rollout assignments and assignments with unknown start times are preserved
when a newer PR closes. Interrupted assignment cleanup is retried using
`status: policy-release-pending`; create that label alongside the other policy
labels before activation. Independent PR checks continue after an API failure,
and the workflow reports the failures at the end.

## Ask for help

The best way to reach us with a question when contributing is to ask on:

* The original github issue
* The kubescape-dev Slack channel

## CRA stewardship and security incident escalation

For projects supported under the Linux Foundation CRA stewardship framework, certain security events must be escalated to the Linux Foundation steward.

Escalate to steward@linuxfoundation.org when either of the following applies:

- **Exploited vulnerabilities:** There is reliable evidence that a malicious actor has exploited the vulnerability, whether the exploitation is ongoing or has stopped.
- **Severe security incidents:** The security of the project's own IT infrastructure has been compromised.

Ordinary vulnerabilities without reliable evidence of exploitation (past or present) do not, by themselves, require CRA escalation.

Escalation must not delay vulnerability remediation. Continue the project's established security response and remediation process while the escalation is handled.

For vulnerability reporting instructions, see [SECURITY.md](SECURITY.md).

## Build and test locally

For the Kubescape CLI, follow [Build from Source](https://github.com/kubescape/kubescape/blob/master/docs/installation.md#build-from-source). It lists the required Go version and tools.

## Pull Request process

1. Open the Pull Request against the repository's default branch (`master` or `main`).
2. Describe the change and link the issue it resolves, if applicable.
3. A maintainer reviews the Pull Request and merges it once it meets the requirements below.

### Requirements for contributions

Before you ask for a review, make sure that:

* every commit is signed off (see [Sign your commits](#sign-your-commits))
* code changes come with tests that cover them
* changes to the interface, such as new commands, flags, environment variables, exposed ports or output formats, are documented in the README or the docs
* bigger changes were discussed in an issue first (see [Working on issues](#working-on-issues))

A Pull Request is merged after a maintainer approves it; reviewers expect applicable CI checks to be green before approving. Some repositories require more than one approval.

## Sign your commits

### Developer Certificate of Origin

All commits to the project must be "signed off", which states that you agree to the terms of the [Developer Certificate of Origin](https://developercertificate.org/).  This is done by adding a "Signed-off-by:" line in the commit message, with your name and email address.

Commits made through the GitHub web application are automatically signed off.

### Configuring Git to sign off commits

First, configure your name and email address in Git global settings:

```
$ git config --global user.name "John Doe"
$ git config --global user.email johndoe@example.com
```

You can now sign off per-commit, or configure Git to always sign off commits per repository.

### Sign off per-commit

Add [`-s`](https://git-scm.com/docs/git-commit#Documentation/git-commit.txt--s) to your Git command line. For example:

```git commit -s -m "Fix issue 64738"```

This is tedious, and if you forget, you'll have to [amend your commit](#fixing-a-commit-where-the-dco-failed).

### Configure a repository to always include sign off

There are many ways to achieve this with Git hooks, but the simplest is to do the following:

```
cd your-repo
curl -Ls https://gist.githubusercontent.com/dixudx/7d7edea35b4d91e1a2a8fbf41d0954fa/raw/prepare-commit-msg -o .git/hooks/prepare-commit-msg
chmod +x .git/hooks/prepare-commit-msg
```

### Use semantic commit messages (optional)

When contributing, you could consider using [conventional commits](https://www.conventionalcommits.org/en/v1.0.0/), in order to improve logs readability and help us to automatically generate `CHANGELOG`s.

Format: `<type>(<scope>): <subject>`

`<scope>` is optional

#### Example

```
feat(cmd): add kubectl plugin
^--^ ^-^   ^----------------^
|    |     |
|    |     +-> subject: summary in present tense.
|    |
|    +-------> scope: point of interest
|
+-------> type: chore, docs, feat, fix, refactor, style, or test.
```

More Examples:
* `feat`: new feature for the user, not a new feature for build script
* `fix`: bug fix for the user, not a fix to a build script
* `docs`: changes to the documentation
* `style`: formatting, missing semi colons, etc; no production code change
* `refactor`: refactoring production code, eg. renaming a variable
* `test`: adding missing tests, refactoring tests; no production code change
* `chore`: updating grunt tasks etc; no production code change

### Fixing a commit where the DCO failed

Check out [this guide](https://github.com/src-d/guide/blob/master/developer-community/fix-DCO.md).
