# Product Backlog - DevInsight AI Lite

The following user stories are prioritized according to
their business value and implementation needs.

## Epic: Track Issues

**US-1: Report an issue.**

As a team member, I want to submit an issue with a title
and description so that the problem can be recorded and tracked.

Acceptance Criteria:

- Given I am logged in, when I submit a valid issue, then it is saved with Open status and my name as the reporter.
- Given a title with fewer than five characters, when I submit the form, then an error appears and my input is preserved.

**US-2: Find issues.**

As a team member, I want to search and filter issues
so that I can quickly find relevant reports.

Acceptance Criteria:

- Given issues with different statuses, when I select Open, then only open issues are displayed.
- Given a search keyword, when I perform a search, then matching titles and descriptions are displayed regardless of letter case.
- Given more than 20 matching issues, when I view the results, then pagination controls are displayed.

**US-3: Track progress.**

As an assigned user, I want to update issue statuses
so that other members can follow the progress.

Acceptance Criteria:

- Given an open issue assigned to me, when I select In Progress, then the status changes without leaving the page.
- Given a resolved issue, when an API client requests a transition to Open, then the system rejects it with an error message.

**US-4: Discuss an issue.**

As a team member, I want to add comments to issues
so that related discussions remain organized.

Acceptance Criteria:

- Given I am logged in, when I submit a valid comment, then it appears immediately with my name and timestamp.
- Given an empty comment, when I submit it, then the system rejects it and displays a validation message.

## Epic: Understand the Work

**US-5: See the big picture.**

As a team leader, I want to view a dashboard
so that I can monitor project progress and issue statistics.

Acceptance Criteria:

- Given multiple projects, when I select a specific project, then the dashboard updates without reloading the entire page.
- Given existing issues, when I open the dashboard, then I see issue counts grouped by status, category and priority.

## Epic: Intelligent Assistance

**US-6: Get a category suggestion.**

As a reporter, I want the system to suggest an issue category
so that I can classify reports more accurately.

Acceptance Criteria:

- Given at least 15 characters of input, when I pause typing, then the system displays a suggested category and confidence score.
- Given a low-confidence prediction, when the suggestion appears, then the system displays a warning about uncertainty.
- Given a suggested category, when I select another category, then my selection overrides the suggestion.

**US-7: Avoid duplicates.**

As a reporter, I want to view similar existing issues
so that I can avoid submitting duplicate reports.

Acceptance Criteria:

- Given a similar existing issue, when I enter a matching description, then the system displays the issue with a similarity score.
- Given no similar issues, when the system completes the search, then it displays a message indicating that no matches were found.

**US-8: Clean up duplicates.**

As a maintainer, I want to review duplicate issues
so that unnecessary repeated reports can be managed.

Acceptance Criteria:

- Given two duplicate issues, when I mark one as a duplicate, then it is closed and linked to the original issue.
- Given a duplicate issue, when it is closed as a duplicate, then a comment records the reason for closing it.

## Epic: Accounts and Safety

**US-9: Have my own account.**

As a user, I want to log in to my account
so that my actions are associated with my identity.

Acceptance Criteria:

- Given valid login credentials, when I submit the login form, then I successfully access my account.
- Given an incorrect password or an unknown email, when I attempt to log in, then the system displays the same generic error message.

**US-10: Protect the work.**

As an administrator, I want to control user permissions
so that unauthorized changes are prevented.

Acceptance Criteria:

- Given a regular user who is neither the reporter nor the assignee, when the user attempts to edit an issue, then access is denied.
- Given a non-administrator user, when the user attempts to delete an issue, then the system rejects the request.

## Epic: Delivery

**US-11: Trust every change.**

As a developer, I want automated tests to run on every
pull request so that errors are detected before deployment.

Acceptance Criteria:

- Given a new pull request, when it is opened, then automated tests start running.
- Given a failed test, when the test execution finishes, then GitHub displays the failure and its details.

**US-12: See it online.**

As a stakeholder, I want to access the application online
so that I can use it without installing software locally.

Acceptance Criteria:

- Given a deployed application, when I open its public URL, then the application loads successfully.
- Given a successful deployment, when I open the issue list, then the application retrieves issues from the hosted database.