
-- get under the tree
turtle.dig()
turtle.forward()


-- mine up the whole tree
while turtle.detectUp() do
	turtle.digUp()
	turtle.up()
end


-- come down the tree
while not turtle.detectDown()
	turtle.down()
end


turtle.suck()