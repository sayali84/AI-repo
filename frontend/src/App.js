import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Card, CardContent, CardHeader, CardTitle } from './components/ui/card';
import { Badge } from './components/ui/badge';
import { Button } from './components/ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/tabs';
import { Progress } from './components/ui/progress';
import { RefreshCw, Building2, Brain, TrendingUp, Users, DollarSign, Calendar, ExternalLink } from 'lucide-react';
import './App.css';

function App() {
  const [aiCompanies, setAiCompanies] = useState([]);
  const [llmLeaderboard, setLlmLeaderboard] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [lastUpdated, setLastUpdated] = useState(null);

  const backendUrl = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8001';

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [companiesResponse, leaderboardResponse] = await Promise.all([
        axios.get(`${backendUrl}/api/ai-companies`),
        axios.get(`${backendUrl}/api/llm-leaderboard`)
      ]);

      if (companiesResponse.data.success) {
        setAiCompanies(companiesResponse.data.data);
      }

      if (leaderboardResponse.data.success) {
        setLlmLeaderboard(leaderboardResponse.data.data);
        setLastUpdated(leaderboardResponse.data.last_updated);
      }
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleRefresh = async () => {
    try {
      setRefreshing(true);
      await axios.post(`${backendUrl}/api/refresh-data`);
      await fetchData();
    } catch (error) {
      console.error('Error refreshing data:', error);
    } finally {
      setRefreshing(false);
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'Unknown';
    return new Date(dateString).toLocaleDateString();
  };

  const getProviderColor = (provider) => {
    const colors = {
      'OpenAI': 'bg-emerald-500',
      'Anthropic': 'bg-amber-500', 
      'Google': 'bg-blue-500',
      'Microsoft': 'bg-cyan-500'
    };
    return colors[provider] || 'bg-gray-500';
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-lg text-gray-600">Loading AI Dashboard...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-3">
              <div className="p-2 bg-gradient-to-br from-blue-600 to-purple-600 rounded-lg">
                <Brain className="h-6 w-6 text-white" />
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-900">AI Industry Dashboard</h1>
                <p className="text-sm text-gray-600">Real-time insights into AI companies & LLM performance</p>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              {lastUpdated && (
                <div className="text-sm text-gray-500 flex items-center">
                  <Calendar className="h-4 w-4 mr-1" />
                  Updated: {formatDate(lastUpdated)}
                </div>
              )}
              <Button 
                onClick={handleRefresh} 
                disabled={refreshing}
                className="bg-blue-600 hover:bg-blue-700"
              >
                <RefreshCw className={`h-4 w-4 mr-2 ${refreshing ? 'animate-spin' : ''}`} />
                {refreshing ? 'Refreshing...' : 'Refresh Data'}
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Tabs defaultValue="companies" className="space-y-8">
          <TabsList className="grid w-full grid-cols-2 lg:w-400">
            <TabsTrigger value="companies" className="flex items-center space-x-2">
              <Building2 className="h-4 w-4" />
              <span>AI Invoicing Companies</span>
            </TabsTrigger>
            <TabsTrigger value="leaderboard" className="flex items-center space-x-2">
              <TrendingUp className="h-4 w-4" />
              <span>LLM Leaderboard</span>
            </TabsTrigger>
          </TabsList>

          {/* AI Companies Tab */}
          <TabsContent value="companies" className="space-y-6">
            <div className="text-center mb-8">
              <h2 className="text-3xl font-bold text-gray-900 mb-2">Top 5 AI Invoicing Solutions in India</h2>
              <p className="text-gray-600">Leading companies transforming invoice processing with AI technology</p>
            </div>

            <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
              {aiCompanies.map((company, index) => (
                <Card key={company.id} className="hover:shadow-lg transition-shadow duration-300 border-0 bg-white/80 backdrop-blur-sm">
                  <CardHeader className="pb-3">
                    <div className="flex justify-between items-start">
                      <div>
                        <CardTitle className="text-lg font-bold text-gray-900 flex items-center">
                          #{index + 1} {company.company_name}
                          <a href={company.website} target="_blank" rel="noopener noreferrer" className="ml-2">
                            <ExternalLink className="h-4 w-4 text-blue-600 hover:text-blue-800" />
                          </a>
                        </CardTitle>
                        <div className="flex items-center space-x-4 mt-2 text-sm text-gray-600">
                          <span className="flex items-center">
                            <Calendar className="h-4 w-4 mr-1" />
                            {company.age_years} years
                          </span>
                          <span className="flex items-center">
                            <DollarSign className="h-4 w-4 mr-1" />
                            {company.funding_amount}
                          </span>
                        </div>
                      </div>
                      <Badge variant="secondary" className="bg-blue-100 text-blue-800">
                        {company.funding_stage}
                      </Badge>
                    </div>
                  </CardHeader>
                  
                  <CardContent className="space-y-4">
                    <div>
                      <h4 className="font-semibold text-gray-900 mb-2">Key Capabilities</h4>
                      <div className="flex flex-wrap gap-2">
                        {company.key_capabilities.map((capability, idx) => (
                          <Badge key={idx} variant="outline" className="text-xs">
                            {capability}
                          </Badge>
                        ))}
                      </div>
                    </div>

                    <div>
                      <h4 className="font-semibold text-gray-900 mb-2">AP Workflows</h4>
                      <div className="flex flex-wrap gap-2">
                        {company.ap_workflows.map((workflow, idx) => (
                          <Badge key={idx} className="text-xs bg-green-100 text-green-800">
                            {workflow}
                          </Badge>
                        ))}
                      </div>
                    </div>

                    <div>
                      <h4 className="font-semibold text-gray-900 mb-2 flex items-center">
                        <Users className="h-4 w-4 mr-1" />
                        Notable Clients
                      </h4>
                      <p className="text-sm text-gray-600">{company.clients.join(', ')}</p>
                    </div>

                    <div>
                      <h4 className="font-semibold text-gray-900 mb-2">Partners</h4>
                      <p className="text-sm text-gray-600">{company.partners.join(', ')}</p>
                    </div>

                    <div className="pt-2 border-t border-gray-200">
                      <p className="text-xs text-gray-500">Source: {company.source}</p>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          {/* LLM Leaderboard Tab */}
          <TabsContent value="leaderboard" className="space-y-6">
            <div className="text-center mb-8">
              <h2 className="text-3xl font-bold text-gray-900 mb-2">Latest LLM Leaderboard</h2>
              <p className="text-gray-600">Performance rankings of the newest models from OpenAI and Microsoft</p>
            </div>

            <div className="space-y-4">
              {llmLeaderboard.map((model, index) => (
                <Card key={model.id} className="border-0 bg-white/80 backdrop-blur-sm hover:shadow-lg transition-shadow duration-300">
                  <CardContent className="p-6">
                    <div className="flex flex-col lg:flex-row lg:items-center justify-between space-y-4 lg:space-y-0">
                      <div className="flex items-center space-x-4">
                        <div className="text-2xl font-bold text-gray-400">#{index + 1}</div>
                        <div>
                          <div className="flex items-center space-x-3">
                            <h3 className="text-xl font-bold text-gray-900">{model.model_name}</h3>
                            <Badge className={`${getProviderColor(model.provider)} text-white`}>
                              {model.provider}
                            </Badge>
                          </div>
                          <div className="flex items-center space-x-4 mt-2 text-sm text-gray-600">
                            <span>Released: {formatDate(model.release_date)}</span>
                            <span>Context: {model.context_length}</span>
                            <span>Pricing: {model.pricing_per_1k}/1K tokens</span>
                          </div>
                        </div>
                      </div>
                      
                      <div className="text-right">
                        <div className="text-3xl font-bold text-blue-600">{model.overall_score}</div>
                        <div className="text-sm text-gray-500">Overall Score</div>
                      </div>
                    </div>

                    <div className="mt-6 grid grid-cols-2 lg:grid-cols-4 gap-4">
                      <div className="space-y-2">
                        <div className="flex justify-between items-center">
                          <span className="text-sm font-medium text-gray-700">Reasoning</span>
                          <span className="text-sm font-bold text-gray-900">{model.reasoning_score}</span>
                        </div>
                        <Progress value={model.reasoning_score} className="h-2" />
                      </div>
                      
                      <div className="space-y-2">
                        <div className="flex justify-between items-center">
                          <span className="text-sm font-medium text-gray-700">Coding</span>
                          <span className="text-sm font-bold text-gray-900">{model.coding_score}</span>
                        </div>
                        <Progress value={model.coding_score} className="h-2" />
                      </div>
                      
                      <div className="space-y-2">
                        <div className="flex justify-between items-center">
                          <span className="text-sm font-medium text-gray-700">Math</span>
                          <span className="text-sm font-bold text-gray-900">{model.math_score}</span>
                        </div>
                        <Progress value={model.math_score} className="h-2" />
                      </div>
                      
                      <div className="space-y-2">
                        <div className="flex justify-between items-center">
                          <span className="text-sm font-medium text-gray-700">Language</span>
                          <span className="text-sm font-bold text-gray-900">{model.language_score}</span>
                        </div>
                        <Progress value={model.language_score} className="h-2" />
                      </div>
                    </div>

                    <div className="mt-4 pt-4 border-t border-gray-200 flex justify-between items-center">
                      <p className="text-xs text-gray-500">Source: {model.source}</p>
                      {model.parameters && (
                        <Badge variant="outline" className="text-xs">
                          {model.parameters} parameters
                        </Badge>
                      )}
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>
        </Tabs>
      </main>

      {/* Footer */}
      <footer className="bg-white/80 backdrop-blur-md border-t border-gray-200 mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="text-center text-gray-600">
            <p>&copy; 2025 AI Industry Dashboard. Data refreshed daily from authoritative sources.</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;