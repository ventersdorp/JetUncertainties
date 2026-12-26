// Intended layering of JetUncertainties, top to bottom.
// "relaxed" = a layer may use every layer below it, and none above it.
model "physical"

relaxed artifact EntryPoints
{
    include "**/JetUncertainties_entries*"
}

relaxed artifact Tools
{
    include "**/JetUncertaintiesTool*"
    include "**/FFJetSmearingTool*"
}

relaxed artifact Correlation
{
    include "**/CorrelationMatrix*"
}

relaxed artifact Grouping
{
    include "**/UncertaintySet*"
    include "**/UncertaintyGroup*"
}

relaxed artifact Components
{
    include "**/*UncertaintyComponent*"
}

relaxed artifact Histograms
{
    include "**/UncertaintyHistogram*"
    include "**/ValidityHistogram*"
    include "**/ResolutionHelper*"
}

artifact Foundation
{
    include "**/UncertaintyEnum*"
    include "**/ConfigHelper*"
    include "**/JetHelpers*"
    include "**/Helpers*"
}
