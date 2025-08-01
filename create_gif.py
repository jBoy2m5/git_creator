# iio.imwrite('team.gif', images, duration = 500, loop = 0)
# iio.imread(filename)

import imageio.v3 as iio

filenames = ['team-pic1.png', 'team-pic2.png']
images = []

for filename in filenames: 
    image = iio.imread(filename)
    images.append(image)

iio.imwrite('team.gif', images, duration = 500, loop = 0)

