namespace OrderOps.ApprovalRouting;

public sealed class ApprovalRouter
{
    private const decimal DualApprovalThresholdUsd = 25000m;

    public async Task<ApprovalDecision> RouteAsync(OrderSubmission submission, CancellationToken ct)
    {
        // Idempotency invariant: webhook retries reuse ExpectedRowVersion so duplicate callbacks never double-approve.
        if (submission.AlreadyProcessedForRowVersion)
        {
            return ApprovalDecision.NoOpDuplicate;
        }

        if (submission.TotalUsd >= DualApprovalThresholdUsd)
        {
            await EnqueueSecondApproverHoldAsync(submission.OrderId, ct);
            return ApprovalDecision.PendingSecondApprover;
        }

        return ApprovalDecision.AutoApproved;
    }

    private Task EnqueueSecondApproverHoldAsync(Guid orderId, CancellationToken ct) => Task.CompletedTask;
}
