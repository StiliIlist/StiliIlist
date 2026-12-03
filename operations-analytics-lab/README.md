# Operations Analytics Lab

Independent synthetic examples for management decision support; not employer data or claimed business outcomes. Run `python operations-analytics-lab/models.py` from the profile repository root. Python standard library only.

| Topic | Formula / decision rule | Example acceptance result |
|---|---|---|
| Forecast | MA = mean of last n observations; smoothing F(t+1)=alpha*A(t)+(1-alpha)*F(t) | 25; 22.5 |
| Regression | slope = covariance/variance; intercept = mean(y)-slope*mean(x) | intercept 1, slope 2 |
| Simulation | average shortage = sum(max(demand-capacity,0))/trials | theoretical 6.67 units, probability 1/3 |
| Transportation | minimize sum(cost*shipment), balanced supply and demand; 2x2 only | cost 110 |
| Inventory | EOQ=sqrt(2DS/H); ROP=ceil(mean*L+z*sd*sqrt(L)) | 322.49; 247 |
| Supply chain | sample variance orders / sample variance demand | 4 |
| Quality | X-bar limits = grand mean +/- A2*Rbar | 9 to 11 |
| Reliability | MTBF/(MTBF+MTTR) | 98.04% |
| Capacity | bottleneck=min(station rates); load=demand/bottleneck | 100; 90% |
| Finance | volume*(price-variable cost)-fixed cost | 200 |

Assumptions: independent demand periods and fixed lead time for ROP; stationary repairable system for availability; comparable units and time periods for capacity; independent discrete simulation trials; A2 supplied by user for subgroup size. No general-purpose LP solver, interactive workbook or production deployment is claimed. Use regression only within a justified range; forecast accuracy requires a holdout. QA is scoped to reference examples, not exhaustive input validation.

## Improvement history
2026-12-03: published ten topic areas and eleven executable reference checks; workflow added. Next: Excel models with transparent formulas, rolling holdout metrics, richer optimization and scenario visualization.
