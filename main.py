from pyscript import display

band = {'Kelsey', 'Selena', 'Alijah', 'Euan', 'Harvey'}
dance = {'Aaron', 'Harvey', 'Adrianna', 'Ramon', 'Jennifer'}

display(band | dance, target='output1')
display(band & dance, target='output2')
display(band - dance, target='output3')
display(dance - band, target='output4')
display(band ^ dance, target='output5')
