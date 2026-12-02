## task 1
- dividing by the magnitude normalises the result
- the magnitude of a vector that embed() returns is 1 so it is returning normalised results

## task 2
tool_to_text(rototiller) = id: 15, tool: Rototiller, category: garden, description: Petrol rototiller for breaking up soil before planting. Requires some experience to operate safely., loan period: 3 days, available: no
id is needed to match up to loans, name is good to refer to, category could be useful depending on question, description essential, loan period and available good knowledge to have too

comparing similarity scores with just name vs full text releaved: 
    0.18644441646135682
    0.35877228007860845

Embedded 18 tools in 70.0 ms

# task 3
Paraphrases:

Question asked: What can tame my garden plants?
Expected top: Hedge trimmer
Actual top 3 (scores): Leaf Blower 0.27 | Rototiller 0.26 | Wheelbarrow 0.19
Is the top 1 right?: no
Is the expected tool in the top 3?: no

Question asked: What can i use to fix clothes?
Expected top: sewing machine
Actual top 3 (scores): Sewing Machine 0.22 | Pressure Washer 0.08 | Leaf Blower 0.08
Is the top 1 right?: yes
Is the expected tool in the top 3?: yes

Question asked: how can i decorate my gate?
Expected top: paint sprayer
Actual top 3 (scores):Paint Sprayer 0.17 | Wheelbarrow 0.09 | Leaf Blower 0.09
Is the top 1 right?: yes

two direct qs:
Question asked: can i get a staple gun here?"
Expected top" staple gun
Actual top 3 (scores): Staple Gun 0.77 | Screwdriver Set 0.41 | Paint Sprayer 0.35
Is the top 1 right?: yes

Question asked: do you have a pressure washer?
Expected top: pressure washer
Actual top 3 (scores): Pressure Washer 0.55 | Leaf Blower 0.29 | Sewing Machine 0.27
Is the top 1 right? yes

two out-of-scope qs
Question asked: whats the weather today?
Actual top 3 (scores):Pressure Washer 0.15 | Rototiller 0.13 | Paint Sprayer 0.13


Question asked: whats the time?
Actual top 3 (scores):Paint Sprayer 0.16 | Screwdriver Set 0.14 | Socket Set 0.14

near miss:
Question asked: can i get an electric sander?"
Actual top 3 (scores): Angle Grinder 0.38 | Pressure Washer 0.36 | Paint Sprayer 0.35
