# Annotation guidelines (film and television tourism review dataset)

## General principle
The sentiment polarity of a sample is determined by the review's **overall attitude
toward the target aspect**. Each sample retains exactly one target aspect and one
sentiment label (positive / neutral / negative).

## Aspect definitions (six categories)
| Aspect | Definition | Typical cues |
|---|---|---|
| landscape_experience | Evaluation of scenery, filming-location appearance, atmosphere, and viewing experience | "scenery is stunning", "exactly like in the drama" |
| transportation_convenience | Accessibility, travel time, parking, and public transport to/from the spot | "hard to get to", "convenient shuttle bus" |
| tourism_services | Staff service, guide quality, queue management, and complaint handling | "staff were friendly", "poor organization" |
| cultural_experience | Cultural atmosphere, heritage value, and drama-related cultural activities | "rich local culture", "meaningless exhibition" |
| supporting_facilities | Restrooms, dining, signage, resting areas, and infrastructure | "few restaurants", "clean facilities" |
| consumption_prices | Ticket price, perceived value for money, and on-site consumption cost | "overpriced tickets", "worth the money" |

## Special cases
1. **Implicit aspects.** If no explicit aspect word appears but the content
   semantically targets one of the six aspects, annotators infer the aspect from
   context and image content. If the aspect cannot be determined, the sample is
   marked "not applicable" instead of being forced into a category.
2. **Mixed sentiment.** If a review expresses both positive and negative attitudes
   toward the same aspect, label the **dominant** attitude. If neither side is
   clearly dominant, label **neutral**.
3. **Text–image disagreement.** The explicit textual evaluation of the aspect is
   the primary basis; the image serves as supplementary evidence. If the text is
   ambiguous and the image provides a clear affective cue, the image is taken into
   account; such cases are recorded as reference cases in the guidelines.

## Procedure and agreement
- Three annotators with NLP backgrounds; unified training and pilot annotation
  before formal labeling.
- Every sample is labeled independently by all three annotators.
- Fleiss' Kappa is computed **after independent annotation and before
  adjudication**: 0.84.
- Disputed samples are resolved by collective discussion and consensus.
- Final dataset: 8,650 aspect-level samples from 5,000 reviews; 35.6% of reviews
  involve a single aspect, 63.5% two or more, 0.9% are implicit-aspect reviews;
  sentiment distribution: positive 42.8%, neutral 24.6%, negative 32.6%.
