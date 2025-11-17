from pyscript import display

band = {'Kelsey', 'Selena', 'Alijah', 'Euan', 'Harvey'}
dance = {'Aaron', 'Harvey', 'Adrianna', 'Ramon', 'Jennifer'}

display(band | dance, target='output')
display(band & dance, target='output')
display(band - dance, target='output')
display(dance - band, target='output')
display(band ^ dance, target='output')