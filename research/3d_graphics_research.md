![alt text](rendering_pipeline.png)

Graphics pipeline: 
1. Stage One 
- Mesh: collection of points joined together with simple geometries 
- Vertex: each individual point, has coordinates x, y, and z 
- Memory buffer: contains a vertex buffer, index buffer, resource buffer, and command buffer 
- Vertex shader: transforms the vertex to a new space where everything is in relation to a camera's position and orientation ("clip-space")
- Perspective projection: scaling the vertices based on their distance from the camera 
- Interpolation: Calculates how the surface changes in between two vertices, more vertices --> more realistic 

2. Stage Two 
- Primitive assembly: how vertices are connected, usually through triangles 

3. Stage Three  
- Rasterization: Determines what triangles are displayed on the screen (3d --> 2d)
- Frustum: the "screen"
- Culling: which triangles aren't in frame, or hidden by another object 
- Aliasing: jagged edges when displaying the final result when they're supposed to be smooth, changing the resolution can fix this issue 

4. Stage Four 
- Fragment shader: determines what color each pixel is, material properties like objects, textures, and light sources 

5. Stage Five 
- Framebuffer: blocks of memory of RGB values displayed by pixels on the screen
- Sometimes a scene requires more than one pass to render everything (ex: lake surface or mirror)
- Rendering APIs: allows programmers to use simplified instructions that are independent of any hardware involved (Direct3D, OpenGL, Vulkan), basically contains all the math 
- GPUs: specialized chips that do these repeated calculations 

Sources: 
- https://medium.com/@jrespinozah/3d-graphics-a-beginners-guide-dbd8e2a0306a 
- https://www.techspot.com/article/1851-3d-game-rendering-explained/ 

Vertex processing: 
- https://www.techspot.com/article/1857-how-to-3d-rendering-vertex-processing/
- 4th value in the column vector is usually labelled as the w-component 
- w = 1: specific position in space, will translate, rotate, and scale 
- w = 0: specific direction, stays pointed in the same way when moved

Quaternions: 
- https://www.youtube.com/watch?v=d4EgbgTm0Bg&t=2s 
- https://www.youtube.com/watch?v=jTgdKoQv738&t=6s 
- 4-dimensional extension of complex numbers (i,j,k fundamental quaternion units)
- multiplying two imaginary numbers = a rotation 
- Stereographic projection: a way of mapping points from 3D onto 2D 

Next Time: 
- https://www.petercollingridge.co.uk/explorations/pygame/using-matrices/ 