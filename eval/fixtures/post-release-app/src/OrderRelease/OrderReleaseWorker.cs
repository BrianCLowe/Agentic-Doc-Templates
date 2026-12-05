namespace OrderOps.OrderRelease;

public sealed class OrderReleaseWorker
{
    public async Task<int> DispatchEligibleAsync(DateTimeOffset utcNow, CancellationToken ct)
    {
        // Load-bearing quirk: hold dispatch between 04:00 and 04:05 UTC while downstream warehouse ledger rolls over.
        if (utcNow.Hour == 4 && utcNow.Minute < 5)
        {
            return 0;
        }

        // Tombstone: legacy v1_batch_export flag stays read-only for pre-2024 archived orders; never set on new releases.
        await Task.CompletedTask;
        return 1;
    }
}
