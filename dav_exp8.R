library(ggplot2)
library(ggridges)
#View(iris)
head(iris)

ggplot(iris, aes(x=Sepal.Length,y=Species,fill=Species))+
  geom_density_ridges(alpha=0.7)+
  scale_fill_brewer(palette="Set3")+
  theme_minimal()+
  ggtitle("Ridge plot of sepal length by species")

#-------------------------------------------------------------------

library(GGally)
ggpairs(iris,columns=1:4, aes(color=Species))+
  ggtitle("Correlogram of Iris Dataset")

#-------------------------------------------------------------------

ggplot(iris, aes(sample=Sepal.Length,color=Species))+
  stat_qq()+
  stat_qq_line()+
  theme_minimal()+
  ggtitle("QQ Plot Sepal Length by Species")

#-------------------------------------------------------------------

library(maps)
world_map <- map_data("world")
ggplot(world_map,aes(long,lat,group=group,fill=region))+
  geom_polygon()+
  theme_void()+
  scale_fill_viridis_d()+
  ggtitle("Chloropleth Map ()World Map Example")