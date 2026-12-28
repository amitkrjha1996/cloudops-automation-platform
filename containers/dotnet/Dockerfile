# .NET 10 multi-stage production image
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src
COPY . .
ARG PROJECT_FILE
RUN test -n "$PROJECT_FILE" && dotnet publish "$PROJECT_FILE" -c Release -o /out /p/UseAppHost=false

FROM mcr.microsoft.com/dotnet/aspnet:10.0
WORKDIR /app
ENV ASPNETCORE_URLS=http://+:8080
COPY --from=build /out .
USER $APP_UID
EXPOSE 8080
ENTRYPOINT ["dotnet", "APP_NAME.dll"]
