from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

# Create PDF
c = canvas.Canvas("superlinear_returns.pdf", pagesize=A4)
width, height = A4

# Page 1
c.drawString(100, 800, "One of the most important things I didn't understand about the world")
c.drawString(100, 780, "when I was a child is the degree to which the returns for performance")
c.drawString(100, 760, "are superlinear.")

c.drawString(100, 730, "Teachers and coaches implicitly told us the returns were linear.")
c.drawString(100, 710, "'You get out,' I heard a thousand times, 'what you put in.' They meant")
c.drawString(100, 690, "well, but this is rarely true. If your product is only half as good as")
c.drawString(100, 670, "your competitor's, you don't get half as many customers. You get no")
c.drawString(100, 650, "customers, and you go out of business.")

c.drawString(100, 620, "It's obviously true that the returns for performance are superlinear in")
c.drawString(100, 600, "business. Some think this is a flaw of capitalism, and that if we changed")
c.drawString(100, 580, "the rules it would stop being true. But superlinear returns for performance")
c.drawString(100, 560, "are a feature of the world, not an artifact of rules we've invented.")

c.showPage()

# Page 2
c.drawString(100, 800, "We see the same pattern in fame, power, military victories, knowledge, and")
c.drawString(100, 780, "even benefit to humanity. In all of these, the rich get richer.")

c.drawString(100, 750, "You can't understand the world without understanding the concept of superlinear")
c.drawString(100, 730, "returns. And if you're ambitious you definitely should, because this will be")
c.drawString(100, 710, "the wave you surf on.")

c.drawString(100, 680, "It may seem as if there are a lot of different situations with superlinear")
c.drawString(100, 660, "returns, but as far as I can tell they reduce to two fundamental causes:")
c.drawString(100, 640, "exponential growth and thresholds.")

c.drawString(100, 610, "The most obvious case of superlinear returns is when you're working on something")
c.drawString(100, 590, "that grows exponentially. For example, growing bacterial cultures. When they grow")
c.drawString(100, 570, "at all, they grow exponentially. But they're tricky to grow. Which means the")
c.drawString(100, 550, "difference in outcome between someone who's adept at it and someone who's not")
c.drawString(100, 530, "is very great.")

c.showPage()

# Page 3
c.drawString(100, 800, "Startups can also grow exponentially, and we see the same pattern there.")
c.drawString(100, 780, "Some manage to achieve high growth rates. Most don't. And as a result you get")
c.drawString(100, 760, "qualitatively different outcomes: the companies with high growth rates tend to")
c.drawString(100, 740, "become immensely valuable, while the ones with lower growth rates may not even survive.")

c.drawString(100, 710, "Y Combinator encourages founders to focus on growth rate rather than absolute numbers.")
c.drawString(100, 690, "It prevents them from being discouraged early on, when the absolute numbers are")
c.drawString(100, 670, "still low. It also helps them decide what to focus on: you can use growth rate")
c.drawString(100, 650, "as a compass to tell you how to evolve the company.")

c.drawString(100, 620, "But the main advantage is that by focusing on growth rate you tend to get something")
c.drawString(100, 600, "that grows exponentially.")

c.drawString(100, 570, "YC doesn't explicitly tell founders that with growth rate 'you get out what you put in,'")
c.drawString(100, 550, "but it's not far from the truth. And if growth rate were proportional to performance,")
c.drawString(100, 530, "then the reward for performance p over time t would be proportional to p^t.")

c.drawString(100, 500, "Even after decades of thinking about this, I find that sentence startling.")

c.showPage()

# Save file
c.save()

print("superlinear_returns.pdf created with 3 pages successfully!")
