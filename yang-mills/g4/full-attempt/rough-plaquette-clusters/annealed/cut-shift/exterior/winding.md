# A winding spatial transporter in the reweighted cut statistic

The original ordered tree and a shortened tree give different gauge-invariant observables. For the high-$x$ group in the [exact decomposition](periodic.md), replacing the long route by the reverse segment changes only the cross term. With $Y$ transported by the shortcut and the remaining vector denoted $A$, the change attributable to the choice of route, in the original standardized units, is
$$
 d_{\rm original}-d_{\rm shortcut}^{(\sigma)}
 =\frac{2\,\operatorname{Cov}\!\left(G,A\cdot[\operatorname{Ad}(W_1)-I]Y\right)}{c\sigma}.
$$
The superscript records that the shortcut is divided by the original $\sigma$, so this difference measures exactly the effect on the numerator. There is no replacement of either normalizing partition.

| Fresh stream | Remaining squared | High group squared | Original cross | Shortcut cross | Original total | Shortcut total in original units |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 14, cold | +0.0047 | +0.0051 | +0.0091 | −0.0055 | +0.0188 | +0.0043 |
| 14, hot | +0.0168 | +0.0042 | +0.0092 | −0.0001 | +0.0302 | +0.0209 |
| 28, cold | −0.1222 | +0.0319 | +0.0065 | −0.0771 | −0.0838 | −0.1675 |
| 28, hot | −0.0021 | +0.0276 | +0.0929 | −0.0947 | +0.1184 | −0.0692 |

The entries use the conditional face and cut integrations and the same per-stream $\mathbb EG$ and original standard deviation. On the fresh fine hot stream, shortening that first path reverses the estimated sign. On the fresh fine cold stream both totals are negative. On both fine histories the measured route effect is comparable to the size of the target. These are paired diagnostics of ten correlated readings in each stream. They establish neither a population sign nor a mechanism dominating the refinement limit. The four histories were replayed at identical seeds for this decomposition; all input observables for the original estimator matched at each origin. The [stencil controls](verify_cut.py) test a random gauge transformation and multiply out the returning segment through the periodic seam. [Raw measurements](measurements.json)

For spatial deconditioning, a concrete test is whether the face weight tilts the correlation between the winding adjoint and the two partial curvatures. Bounds on a single unweighted Wilson line or on the fraction of coefficient power in a box leave this mixed term undetermined.
