library(plotly)
data <- data.frame(
  product_line = c(
    "Suspension & traction",
    "Frame & body",
    "Electrical system",
    "Braking system",
    "Engine",
    "Miscellaneous"
  ),
  total = c(25300, 23900, 15100, 13300, 13100, 9400),
  quantity = c(120, 110, 90, 80, 85, 60),
  unit_price = c(210, 220, 170, 165, 155, 150)
)

donut_chart<- plot_ly(data,labels =~product_line,values=~total,
                      type='pie', hole=0.4, 
                      marker=list(colors=c('pink','cyan','orange',
                                           'brown','grey','purple')))%>%
  layout(title="Donut Chart: Sales Proportion")
donut_chart

#-------------------------------------------------------

funnel_chart <- plot_ly(data,type='funnel',y=~product_line,x=~total,
                        marker=list(color='magenta'))%>%
  layout(title="Funnel Chart: Sales flow by Product Line")
funnel_chart

#-------------------------------------------------------

surface_3d<- plot_ly(z=matrix(rnorm(25),5,5), type="surface",
                     colorscale="Rainbow")%>%
  layout(title="3d surface plot")
surface_3d

#-------------------------------------------------------

mesh_3d<-plot_ly(data,x=~total, y=~quantity, z=~unit_price,
                 type='mesh3d', intensity=~unit_price,
                 colorscale='Electric')%>%
  layout(title="Sales, Quantity and Unit price")
mesh_3d
