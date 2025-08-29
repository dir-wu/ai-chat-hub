import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Textarea } from '@/components/ui/textarea.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Send, Bot, Settings, History, User } from 'lucide-react'
import './App.css'

function App() {
  const [question, setQuestion] = useState('')
  const [responses, setResponses] = useState({
    gemini: '',
    perplexity: '',
    grok: '',
    chatgpt: ''
  })
  const [loading, setLoading] = useState({
    gemini: false,
    perplexity: false,
    grok: false,
    chatgpt: false
  })
  const [showSettings, setShowSettings] = useState(false)
  const [showHistory, setShowHistory] = useState(false)

  const aiPlatforms = [
    { 
      id: 'gemini', 
      name: 'Gemini', 
      color: 'bg-blue-500',
      description: 'Google AI'
    },
    { 
      id: 'perplexity', 
      name: 'Perplexity', 
      color: 'bg-purple-500',
      description: 'AI搜尋引擎'
    },
    { 
      id: 'grok', 
      name: 'Grok', 
      color: 'bg-green-500',
      description: 'xAI'
    },
    { 
      id: 'chatgpt', 
      name: 'ChatGPT', 
      color: 'bg-orange-500',
      description: 'OpenAI'
    }
  ]

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!question.trim()) return

    // 設置所有平台為載入狀態
    setLoading({
      gemini: true,
      perplexity: true,
      grok: true,
      chatgpt: true
    })

    // 清空之前的回答
    setResponses({
      gemini: '',
      perplexity: '',
      grok: '',
      chatgpt: ''
    })

    try {
      // 呼叫後端API來獲取所有平台的回答
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        credentials: 'include', // 包含 session cookies
        body: JSON.stringify({ question })
      })

      if (response.ok) {
        const data = await response.json()
        setResponses(data.responses)
      } else {
        const errorData = await response.json()
        // 如果是未登入錯誤，顯示提示
        if (response.status === 401) {
          setResponses({
            gemini: '請先註冊或登入以使用AI對話功能',
            perplexity: '請先註冊或登入以使用AI對話功能',
            grok: '請先註冊或登入以使用AI對話功能',
            chatgpt: '請先註冊或登入以使用AI對話功能'
          })
        } else {
          // 其他錯誤
          const errorMsg = errorData.error || '發生未知錯誤'
          setResponses({
            gemini: errorMsg,
            perplexity: errorMsg,
            grok: errorMsg,
            chatgpt: errorMsg
          })
        }
      }
    } catch (error) {
      console.error('Error:', error)
      const errorMsg = '網路連線錯誤，請檢查網路連線'
      setResponses({
        gemini: errorMsg,
        perplexity: errorMsg,
        grok: errorMsg,
        chatgpt: errorMsg
      })
    } finally {
      setLoading({
        gemini: false,
        perplexity: false,
        grok: false,
        chatgpt: false
      })
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 dark:from-slate-900 dark:to-slate-800">
      {/* 頂部導航 */}
      <header className="bg-white/80 dark:bg-slate-900/80 backdrop-blur-sm border-b border-slate-200 dark:border-slate-700 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-3">
              <Bot className="h-8 w-8 text-blue-600" />
              <h1 className="text-xl font-bold text-slate-900 dark:text-white">
                AI Chat Hub
              </h1>
            </div>
            <div className="flex items-center space-x-2">
              <Button
                variant="ghost"
                size="sm"
                onClick={() => setShowHistory(!showHistory)}
                className="flex items-center space-x-2"
              >
                <History className="h-4 w-4" />
                <span>歷史記錄</span>
              </Button>
              <Button
                variant="ghost"
                size="sm"
                onClick={() => setShowSettings(!showSettings)}
                className="flex items-center space-x-2"
              >
                <Settings className="h-4 w-4" />
                <span>設定</span>
              </Button>
              <Button variant="ghost" size="sm">
                <User className="h-4 w-4" />
              </Button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* 問題輸入區域 */}
        <div className="mb-8">
          <Card className="shadow-lg border-0 bg-white/70 dark:bg-slate-800/70 backdrop-blur-sm">
            <CardHeader>
              <CardTitle className="text-center text-2xl font-bold text-slate-800 dark:text-white">
                向四個AI平台同時提問
              </CardTitle>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="relative">
                  <Textarea
                    placeholder="請輸入您的問題..."
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    className="min-h-[120px] text-lg resize-none border-2 border-slate-200 dark:border-slate-600 focus:border-blue-500 dark:focus:border-blue-400 rounded-xl"
                  />
                </div>
                <div className="flex justify-center">
                  <Button
                    type="submit"
                    size="lg"
                    disabled={!question.trim() || Object.values(loading).some(Boolean)}
                    className="px-8 py-3 text-lg font-semibold bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 rounded-xl shadow-lg transform transition-all duration-200 hover:scale-105"
                  >
                    <Send className="h-5 w-5 mr-2" />
                    {Object.values(loading).some(Boolean) ? '處理中...' : '發送問題'}
                  </Button>
                </div>
              </form>
            </CardContent>
          </Card>
        </div>

        {/* AI回答區域 */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {aiPlatforms.map((platform) => (
            <Card
              key={platform.id}
              className="shadow-lg border-0 bg-white/70 dark:bg-slate-800/70 backdrop-blur-sm hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1"
            >
              <CardHeader className="pb-3">
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <div className={`w-3 h-3 rounded-full ${platform.color}`} />
                    <CardTitle className="text-lg font-bold text-slate-800 dark:text-white">
                      {platform.name}
                    </CardTitle>
                  </div>
                  <Badge variant="secondary" className="text-xs">
                    {platform.description}
                  </Badge>
                </div>
              </CardHeader>
              <CardContent>
                <div className="min-h-[200px] max-h-[400px] overflow-y-auto">
                  {loading[platform.id] ? (
                    <div className="flex items-center justify-center h-32">
                      <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
                      <span className="ml-3 text-slate-600 dark:text-slate-300">
                        {platform.name} 思考中...
                      </span>
                    </div>
                  ) : responses[platform.id] ? (
                    <div className="prose prose-sm dark:prose-invert max-w-none">
                      <p className="text-slate-700 dark:text-slate-300 leading-relaxed">
                        {responses[platform.id]}
                      </p>
                    </div>
                  ) : (
                    <div className="flex items-center justify-center h-32 text-slate-400 dark:text-slate-500">
                      <Bot className="h-8 w-8 mr-2" />
                      <span>等待問題...</span>
                    </div>
                  )}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* 設定面板 (簡化版) */}
        {showSettings && (
          <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
            <Card className="w-full max-w-md mx-4">
              <CardHeader>
                <CardTitle>AI平台設定</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <p className="text-sm text-slate-600 dark:text-slate-400">
                  設定功能將在後端完成後實現
                </p>
                <Button
                  onClick={() => setShowSettings(false)}
                  className="w-full"
                >
                  關閉
                </Button>
              </CardContent>
            </Card>
          </div>
        )}

        {/* 歷史記錄面板 (簡化版) */}
        {showHistory && (
          <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
            <Card className="w-full max-w-2xl mx-4 max-h-[80vh] overflow-y-auto">
              <CardHeader>
                <CardTitle>對話歷史記錄</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <p className="text-sm text-slate-600 dark:text-slate-400">
                  歷史記錄功能將在後端完成後實現
                </p>
                <Button
                  onClick={() => setShowHistory(false)}
                  className="w-full"
                >
                  關閉
                </Button>
              </CardContent>
            </Card>
          </div>
        )}
      </main>
    </div>
  )
}

export default App

