# WhileYouWait — customer-facing healthcare SaaS integration

**Author:** Umair Inam (Muhammad Umair), CodeSync Labs.

## Customer problem

WhileYouWait helps clinics manage waiting-room screens. The practical challenge is designing an accessible management interface for clinic operators and integrating their screen workflow with an existing digital-signage system rather than asking them to manage disconnected tools.

## Scope and evidence

The public client story identifies WhileYouWait as a healthcare platform and the work as front-end development integrating Yodeck. Founder Sandy Wilkinson publicly shared a video testimonial. The portfolio also points to original Upwork feedback from the client. These sources support the project relationship and integration scope; they do not establish a quantified financial or clinical outcome.

## Delivery approach

A customer-facing integration involves clarifying clinic roles, separating management responsibilities, mapping display state to the signage provider and making routine actions understandable for non-technical operators. A useful delivery artifact is a simple screen-management workflow with predictable state and clear integration feedback.

The following is a design and acceptance checklist for similar deployments, not an assertion that all items were delivered or formally audited on this project:

| Workflow | Acceptance criterion |
| --- | --- |
| Clinic operator opens screen management | Operator can identify the correct assigned screen with appropriate access. |
| Management interface changes screen content | UI communicates the intended action and provider status; errors do not appear as success. |
| Provider unavailable | Operator receives clear status or fallback instructions. |
| Multi-clinic access | One clinic cannot access another clinic's data or screen controls without permission. |
| Support handoff | A redacted reproduction and the status of the external integration are available to the support team. |

## Client evidence

- [Sandy Wilkinson's public video testimonial](https://www.linkedin.com/feed/update/urn:li:activity:7486964334103826432/)
- [Client reviews on Umair's portfolio](https://umair-portfolio-brown-one.vercel.app/reviews)
- [Original Upwork profile and feedback](https://www.upwork.com/freelancers/~01d25155cf2184ac9c)

No private clinic data or medical claims are included. No revenue, time-savings, patient outcomes or performance figures are presented without measurement.

## Lessons for founders

A custom SaaS frontend is not just a visual layer. It needs to communicate real external system state and the user's scope of access. For a client-facing platform, discovery, predictable integration behavior, clear failure states and maintainable handoff matter as much as feature delivery.

## Discuss a project

If you are building a SaaS dashboard or integrating an existing provider, share your target user roles, the external systems, and the workflow you need to automate.

[Portfolio](https://umair-portfolio-brown-one.vercel.app/) · [Book a discussion](https://calendly.com/umairinam76/30min) · [Hire on Upwork](https://www.upwork.com/freelancers/~01d25155cf2184ac9c) · [LinkedIn](https://www.linkedin.com/in/umair-inam-b1a064158/)
