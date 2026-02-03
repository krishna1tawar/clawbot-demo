function main() {
  var campaigns = AdsApp.campaigns().get()
  while (campaigns.hasNext()) {
    var campaign = campaigns.next()
    Logger.log(campaign.getName())
  }
}